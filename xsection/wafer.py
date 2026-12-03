"""2D wafer cross-section model built on shapely.

Coordinates: x is lateral position in micrometres, z is height in drawing
units. The silicon surface starts at z = 0. Drawing units equal micrometres
for thick films; films thinner than about 0.1 um are drawn thicker than scale
(see each flow's THICK table). The renderer applies the vertical exaggeration.

Every process step is a method that transforms the geometry:
  deposit      conformal / directional (sputter-like) / mixed
  spin_coat    planarizing liquid film (photoresist, SOD, polyimide)
  etch         anisotropic or isotropic, through whatever masks the geometry
               itself contains (the etch front only advances into target
               materials, so resist and hard masks block it naturally)
  oxidize      thermal oxidation with 0.44 x thickness Si consumption, mask
               aware (nitride blocks, bird's beak decay under nitride edges)
  oxidize_conformal  thin thermal oxide on any exposed Si wall (trench liner)
  implant      per-column ion range through the stack, doped band in Si
  anneal       dopant diffusion (buffer, clipped to Si)
  cmp          planar cut
  reflow       surface smoothing of a glass layer
  expose/develop  positive resist exposure through a Mask, then removal
"""
from __future__ import annotations

import copy
import math
from dataclasses import dataclass, field

import numpy as np
import shapely
from shapely.affinity import translate
from shapely.geometry import (GeometryCollection, LineString, MultiPolygon,
                              Polygon, box)
from shapely.ops import unary_union

from .materials import DOPANTS, SOLIDS, STOPPING

GRID = 1e-5
EMPTY = GeometryCollection()
SI_KEYS = ("si",)


# --------------------------------------------------------------------------
# geometry helpers
# --------------------------------------------------------------------------
def polys(g) -> list[Polygon]:
    if g is None or g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if hasattr(g, "geoms"):
        out = []
        for p in g.geoms:
            out.extend(polys(p))
        return out
    return []


def clean(g, min_area=1e-6):
    """Valid, polygon-only, snapped geometry with slivers removed."""
    if g is None or g.is_empty:
        return EMPTY
    g = shapely.make_valid(g)
    g = shapely.set_precision(g, GRID)
    ps = [p for p in polys(g) if p.area > min_area]
    if not ps:
        return EMPTY
    out = unary_union(ps)
    # drop zero-width spikes
    out = out.buffer(0)
    return out if not out.is_empty else EMPTY


def sweep(g, dz):
    """Exact Minkowski sum of g with the vertical segment [0, dz]."""
    quads = []
    for p in polys(g):
        for ring in [p.exterior, *p.interiors]:
            c = np.asarray(ring.coords)
            a, b = c[:-1], c[1:]
            keep = np.abs(a[:, 0] - b[:, 0]) > 1e-12
            a, b = a[keep], b[keep]
            if len(a):
                off = np.array([0.0, dz])
                quads.append(np.stack([a, b, b + off, a + off, a], axis=1))
    parts = [g, translate(g, 0, dz)]
    if quads:
        parts.append(shapely.union_all(shapely.polygons(np.concatenate(quads))))
    return unary_union(parts)


def region_between(xs, lo, hi):
    """Polygon between two curves z = lo(x) and z = hi(x)."""
    pts = list(zip(xs, hi)) + list(zip(xs[::-1], lo[::-1]))
    return clean(Polygon(pts))


def smooth(y, sigma_samples):
    if sigma_samples <= 0:
        return y.copy()
    r = int(math.ceil(3 * sigma_samples))
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma_samples) ** 2)
    k /= k.sum()
    yp = np.pad(y, r, mode="edge")
    return np.convolve(yp, k, mode="valid")


def column_segments(g, xs, zlo=None, zhi=None):
    """For each x, list of (zbot, ztop) intervals inside geometry g, top first.
    Even-odd crossing rule on all ring edges (fast, vectorized)."""
    xs = np.asarray(xs, float)
    edges = []
    for p in polys(g):
        for ring in [p.exterior, *p.interiors]:
            c = np.asarray(ring.coords)
            edges.append(np.hstack([c[:-1], c[1:]]))
    out = [[] for _ in xs]
    if not edges:
        return out
    E = np.concatenate(edges)
    E = E[np.abs(E[:, 0] - E[:, 2]) > 1e-12]
    xa, za, xb, zb = E.T
    lo, hi = np.minimum(xa, xb), np.maximum(xa, xb)
    for c0 in range(0, len(xs), 256):
        X = xs[c0:c0 + 256, None]
        hit = (lo[None, :] <= X) & (X < hi[None, :])
        t = (X - xa[None, :]) / (xb - xa)[None, :]
        Z = za[None, :] + t * (zb - za)[None, :]
        for j in range(X.shape[0]):
            z = np.sort(Z[j, hit[j]])
            if len(z) < 2:
                continue
            pairs = [(z[k], z[k + 1]) for k in range(0, len(z) - 1, 2) if z[k + 1] - z[k] > 1e-6]
            out[c0 + j] = sorted(pairs, key=lambda q: -q[1])
    return out


def _lines(g):
    if g is None or g.is_empty:
        return []
    if isinstance(g, LineString):
        return [g]
    if hasattr(g, "geoms"):
        out = []
        for p in g.geoms:
            out.extend(_lines(p))
        return out
    return []


# --------------------------------------------------------------------------
# annotations
# --------------------------------------------------------------------------
@dataclass
class Tag:
    text: str
    kind: str          # "mat" or "dop"
    key: str
    x: float
    which: str = "top"  # "top", "bottom", or a float z hint
    inside: bool = True  # False forces a margin label with a leader line


@dataclass
class Mask:
    number: str
    name: str
    chrome: list[tuple[float, float]]   # opaque x intervals
    field: str                          # "clear field" or "dark field"

    def clear_intervals(self, x0, x1):
        out, cur = [], x0
        for a, b in sorted(self.chrome):
            if a > cur:
                out.append((cur, a))
            cur = max(cur, b)
        if cur < x1:
            out.append((cur, x1))
        return out


@dataclass
class Overlay:
    mask: Mask | None = None
    exposure: bool = False
    implant: str | None = None
    sputter: str | None = None   # text for Ar+ / H2 plasma arrows
    note: str | None = None
    nodiff: bool = False         # do not outline changes (e.g. wafer flip)


# --------------------------------------------------------------------------
# the wafer
# --------------------------------------------------------------------------
class Wafer:
    def __init__(self, x0, x1, zbot=-2.6, dx=0.02):
        self.x0, self.x1, self.zbot = x0, x1, zbot
        self.dx = dx
        self.xs = np.linspace(x0 + 1e-7, x1 - 1e-7, int(round((x1 - x0) / dx)) + 1)
        self.mats: dict = {"si": box(x0, zbot, x1, 0.0)}
        self.dops: dict = {}
        self.tags: list[Tag] = []
        self.overlay = Overlay()
        # air pockets that are real (released nanosheet gaps reached from the
        # direction normal to the page); heal() leaves them open
        self.voids = EMPTY

    # ---- basic accessors -------------------------------------------------
    def snapshot(self):
        s = copy.copy(self)
        s.mats = dict(self.mats)
        s.dops = dict(self.dops)
        s.tags = list(self.tags)
        s.overlay = copy.copy(self.overlay)
        return s

    def solid(self, keys=None):
        keys = keys or self.mats.keys()
        return unary_union([self.mats[k] for k in keys if k in self.mats])

    def window(self, top=60.0):
        return box(self.x0, self.zbot, self.x1, top)

    def air(self):
        return clean(self.window().difference(self.solid()))

    def silicon(self):
        return self.solid(SI_KEYS)

    def set(self, key, g):
        g = clean(g)
        if g.is_empty:
            self.mats.pop(key, None)
        else:
            self.mats[key] = g

    def add(self, key, g):
        self.set(key, unary_union([self.mats.get(key, EMPTY), g]))

    def heal(self):
        """Remove numerical debris: hairline fragments of any material and air
        pockets that are not connected to the open air above the wafer
        (this model has no real voids). Pockets go to the neighbour that
        shares the most boundary."""
        for k in list(self.mats):
            ps = polys(self.mats[k])
            others = self.solid([j for j in self.mats if j != k])
            keep = [p for p in ps if not p.buffer(-0.004).is_empty
                    and p.distance(others) < 1e-3]
            if len(keep) != len(ps):
                self.set(k, unary_union(keep))
        air = self.air()
        top = box(self.x0, 59, self.x1, 60)
        keep_v = self.voids.buffer(-1e-3) if not self.voids.is_empty else EMPTY
        for p in polys(air):
            if p.intersects(top):
                continue
            if not keep_v.is_empty and p.intersection(keep_v).area > 1e-4:
                continue
            pb = p.buffer(2e-3)
            best = max(self.mats, key=lambda k: pb.intersection(self.mats[k]).area)
            self.mats[best] = clean(unary_union([self.mats[best], p.buffer(1e-5)]))
        return self

    def top_profile(self, g=None, xs=None):
        g = self.solid() if g is None else g
        xs = self.xs if xs is None else xs
        segs = column_segments(g, xs, self.zbot - 1, 60)
        return np.array([s[0][1] if s else np.nan for s in segs])

    def _clip_dops(self):
        si = self.silicon()
        for k in list(self.dops):
            g = clean(self.dops[k].intersection(si))
            if g.is_empty:
                del self.dops[k]
            else:
                self.dops[k] = g

    # ---- annotations -------------------------------------------------------
    def tag(self, text, kind, key, x, which="top", inside=True):
        """Label a region. The label is pinned to the height where the region
        is found now, so it keeps pointing at the same layer when later films
        of the same material are added above it."""
        self.tags = [t for t in self.tags if t.text != text]
        t = Tag(text, kind, key, x, which, inside)
        r = self.resolve_tag(t)
        if r is not None:
            t.which = float(r[3])
        self.tags.append(t)
        return self

    def untag(self, *texts):
        self.tags = [t for t in self.tags if t.text not in texts]
        return self

    def resolve_tag(self, t: Tag, tol=0.45):
        """Return (x, zbot, ztop, zanchor) of the tagged region, or None."""
        g = self.mats.get(t.key) if t.kind == "mat" else self.dops.get(t.key)
        if g is None or g.is_empty:
            return None
        segs = column_segments(g, np.array([t.x]), self.zbot - 1, 60)[0]
        if not segs:
            return None
        if t.which == "top":
            s = segs[0]
        elif t.which == "bottom":
            s = segs[-1]
        else:
            h = float(t.which)
            dist = lambda q: 0.0 if q[0] <= h <= q[1] else min(abs(h - q[0]), abs(h - q[1]))
            s = min(segs, key=dist)
            if dist(s) > tol:
                return None
            if s[0] <= h <= s[1]:
                return (t.x, s[0], s[1], h)
        zc = (s[0] + s[1]) / 2
        if s[1] - s[0] > 0.6:   # tall merged region: anchor near the named edge
            zc = s[1] - 0.2 if t.which != "bottom" else s[0] + 0.2
        return (t.x, s[0], s[1], zc)

    def prune_tags(self):
        self.tags = [t for t in self.tags if self.resolve_tag(t) is not None]

    def note(self, text):
        self.overlay.note = text
        return self

    # ---- deposition ------------------------------------------------------
    def deposit(self, key, t, conformality=1.0):
        """CVD/PVD film. conformality=1: fully conformal (LPCVD).
        conformality<1: sidewalls get conformality*t, flat tops get t
        (sputtering, PECVD)."""
        self.heal()
        S = self.solid()
        grow = sweep(S, t)
        if conformality > 0:
            grow = unary_union([grow, S.buffer(conformality * t, quad_segs=8)])
        new = grow.difference(S).intersection(self.window())
        self.add(key, new)
        return self

    def deposit_on(self, key, t, on_keys, conformality=1.0):
        """Selective growth: film forms only on surfaces of on_keys (e.g.
        selective epitaxy or W only on Si). Grows into air."""
        base = self.solid(on_keys)
        grow = unary_union([sweep(base, t), base.buffer(conformality * t)])
        new = grow.intersection(self.air())
        self.add(key, new)
        return self

    def spin_coat(self, key, t, planarity=0.6, sigma=2.0):
        """Liquid film (resist, SOD, polyimide): top surface partly smoothed."""
        self.heal()
        h = self.top_profile()
        hs = smooth(h, sigma / self.dx)
        top = (1 - planarity) * h + planarity * hs + t
        top = np.maximum(top, h + 0.35 * t)
        region = region_between(self.xs, np.full_like(h, self.zbot), top)
        self.add(key, region.intersection(self.air()))
        return self

    def fill_planar(self, key, level):
        """Fill all air below a flat level (idealized overfill before CMP)."""
        self.add(key, box(self.x0, self.zbot, self.x1, level).intersection(self.air()))
        return self

    # ---- removal ---------------------------------------------------------
    def strip(self, *keys):
        for k in keys:
            self.mats.pop(k, None)
        return self

    def etch(self, targets, depth, mode="aniso", dz=None):
        """Remove target materials only; everything else (resist, hard
        masks, stop layers) blocks the etch front.
        aniso: front moves straight down (dry, ion-assisted), column model.
        iso:   front moves equally in all directions (wet / chemical)."""
        if isinstance(targets, str):
            targets = [targets]
        targets = [k for k in targets if k in self.mats]
        if not targets:
            return self
        if mode == "aniso":
            R = self._aniso_removal(targets, depth)
        else:
            T = clean(self.solid(targets))
            front = self.air()
            removed = []
            n = max(1, int(math.ceil(depth / (dz or 0.04))))
            step = depth / n
            for _ in range(n):
                new = clean(front.buffer(step, quad_segs=4).intersection(T), 1e-7)
                if new.is_empty:
                    break
                removed.append(new)
                T = clean(T.difference(new), 1e-7)
                front = new
            R = unary_union(removed).buffer(1e-6) if removed else EMPTY
        if not R.is_empty:
            for k in targets:
                g = self.mats[k].difference(R)
                # remove hairline remnants left along the cut surface
                g = g.buffer(-0.003, join_style="mitre").buffer(0.003, join_style="mitre")
                self.set(k, g.intersection(self.mats[k]))
        self._clip_dops()
        return self

    def _aniso_removal(self, targets, depth):
        xs = self.xs
        segs = {k: column_segments(g, xs, self.zbot - 1, 60) for k, g in self.mats.items()}
        boxes = []
        for i, x in enumerate(xs):
            col = sorted(((a, b, k) for k in segs for (a, b) in segs[k][i]), key=lambda s: -s[1])
            budget = depth
            for (a, b, k) in col:
                if k not in targets:
                    break
                cut = min(b - a, budget)
                boxes.append((x - self.dx / 2, b - cut, x + self.dx / 2, b + 1e-4))
                budget -= cut
                if budget <= 1e-9:
                    break
        if not boxes:
            return EMPTY
        bx = np.array(boxes)
        R = shapely.union_all(shapely.box(bx[:, 0], bx[:, 1], bx[:, 2], bx[:, 3]))
        return R

    def etch_blanket_aniso(self, targets, depth):
        """Anisotropic etchback without a mask (spacers, contact clean)."""
        return self.etch(targets, depth, "aniso")

    def cmp(self, z):
        cut = box(self.x0, self.zbot - 1, self.x1, z)
        for k in list(self.mats):
            self.set(k, self.mats[k].intersection(cut))
        return self

    # ---- lithography -----------------------------------------------------
    def show_mask(self, mask: Mask, exposure=False):
        self.overlay.mask = mask
        self.overlay.exposure = exposure
        return self

    def expose(self, mask: Mask):
        """Positive resist: resist under clear mask areas becomes soluble."""
        self.show_mask(mask, exposure=True)
        pr = self.mats.get("pr", EMPTY)
        clear = unary_union([box(a, self.zbot, b, 60)
                             for a, b in mask.clear_intervals(self.x0, self.x1)])
        self.set("pr_x", unary_union([self.mats.get("pr_x", EMPTY), pr.intersection(clear)]))
        self.set("pr", pr.difference(clear))
        return self

    def develop(self):
        self.strip("pr_x")
        return self

    # ---- thermal ---------------------------------------------------------
    def oxidize(self, t, bird_beak=0.0, diffuse=None, consume=0.44,
                blockers=("nitride",)):
        """Thermal oxidation of the top Si surface (heightmap model).

        t          oxide thickness grown on bare Si
        bird_beak  decay length of lateral oxidant diffusion under nitride
        diffuse    {dopant_key: length} dopant diffusion during the cycle
        Existing oxide slows growth (parabolic limit: x^2 = x0^2 + t^2).
        Everything above the Si surface is lifted by the volume expansion.
        """
        xs, si = self.xs, self.silicon()
        zs = self.top_profile(si)
        ox = self.mats.get("oxide", EMPTY)
        ox_segs = column_segments(ox, xs, self.zbot - 1, 60) if not ox.is_empty else [[]] * len(xs)
        blk = self.solid([k for k in blockers if k in self.mats])
        blk_segs = column_segments(blk, xs, self.zbot - 1, 60) if not blk.is_empty else [[]] * len(xs)
        t0 = np.zeros_like(xs)
        covered = np.zeros(len(xs), bool)
        for i, z in enumerate(zs):
            for (a, b) in ox_segs[i]:
                if abs(a - z) < 1e-3:
                    t0[i] = b - a
            covered[i] = any(a >= z - 1e-6 for a, b in blk_segs[i])
        # lateral decay of oxidant under nitride edges
        f = np.where(covered, 0.0, 1.0)
        if bird_beak > 0 and covered.any() and (~covered).any():
            open_x = xs[~covered]
            d = np.min(np.abs(xs[:, None] - open_x[None, :]), axis=1)
            f = np.where(covered, np.exp(-(d / bird_beak) ** 2), 1.0)
            f = smooth(f, 0.35 * bird_beak / self.dx)
        tn = np.sqrt(t0 ** 2 + (t * f) ** 2)
        delta = tn - t0
        z_new = zs - consume * delta
        lift = (1 - consume) * delta

        def warp(coords):
            x, z = coords[:, 0], coords[:, 1]
            zsurf = np.interp(x, xs, zs)
            dz = np.interp(x, xs, lift)
            return np.stack([x, np.where(z >= zsurf - 1e-4, z + dz, z)], axis=1)

        for k in list(self.mats):
            if k in SI_KEYS:
                continue
            self.set(k, shapely.transform(shapely.segmentize(self.mats[k], 0.05), warp))
        band = region_between(xs, z_new, z_new + tn)
        keep = box(self.x0, self.zbot - 1, self.x1, 60).difference(
            region_between(xs, z_new, np.full_like(xs, 60.0)))
        self.set("si", self.mats["si"].intersection(keep))
        self.add("oxide", band.difference(self.solid([k for k in self.mats if k != "oxide"])))
        if diffuse:
            self.anneal(diffuse)
        self._clip_dops()
        return self

    def oxidize_conformal(self, t, targets=("si",), consume=0.44):
        """Thin oxide on every exposed wall of targets (trench liner, poly
        re-oxidation). Consumes consume*t inward, grows (1-consume)*t outward."""
        air = self.air()
        T = self.solid([k for k in targets if k in self.mats])
        consumed = T.intersection(air.buffer(consume * t, quad_segs=6))
        grown = air.intersection(T.buffer((1 - consume) * t, quad_segs=6))
        for k in targets:
            if k in self.mats:
                self.set(k, self.mats[k].difference(consumed))
        self.add("oxide", unary_union([consumed, grown]))
        self._clip_dops()
        return self

    def silicide(self, key, t_consume, t_grow, on=("si", "poly")):
        """Self-aligned silicide: metal reacts only where it touches exposed
        Si or poly. Consumes t_consume of silicon, grows t_grow above it.
        (The metal deposition and the selective strip of unreacted metal are
        implied; the result after the strip is drawn.)"""
        air = self.air()
        conv = []
        for k in on:
            if k in self.mats:
                c = clean(self.mats[k].intersection(air.buffer(t_consume, quad_segs=6)))
                if not c.is_empty:
                    conv.append(c)
                    self.set(k, self.mats[k].difference(c))
        if conv:
            C = unary_union(conv)
            grown = sweep(C, t_grow).intersection(air)
            self.add(key, unary_union([C, grown]))
        self._clip_dops()
        return self

    def react(self, metal, key, t_consume, t_grow, on=("si", "poly")):
        """Silicide formed where a deposited metal touches Si/poly (e.g. Co
        under a TiN cap): consumes t_consume of silicon and t_grow of metal."""
        M = self.mats.get(metal)
        if M is None:
            return self
        conv = []
        for k in on:
            if k in self.mats:
                c = clean(self.mats[k].intersection(M.buffer(t_consume, quad_segs=6)))
                if not c.is_empty:
                    conv.append(c)
                    self.set(k, self.mats[k].difference(c))
        if conv:
            C = unary_union(conv)
            used = clean(M.intersection(C.buffer(t_grow, quad_segs=6)))
            self.set(metal, M.difference(used))
            self.add(key, unary_union([C, used]))
        self._clip_dops()
        return self

    def remove_in(self, key, intervals):
        """Remove a material inside x intervals (photo-patterned layers such
        as photosensitive polyimide)."""
        cut = unary_union([box(a, self.zbot - 1, b, 60) for a, b in intervals])
        if key in self.mats:
            self.set(key, self.mats[key].difference(cut))
        return self

    def dop_to_mat(self, dop, key):
        """Turn a dopant region into a new solid (SIMOX: O-rich Si -> SiO2)."""
        g = self.dops.pop(dop, None)
        if g is not None:
            self.set("si", self.mats["si"].difference(g))
            self.add(key, g)
            self._clip_dops()
        return self

    def reflow_ball(self, key, base_key):
        """Solder reflow: each solder block becomes a circular cap of equal
        area resting on the top of base_key (surface tension)."""
        from shapely.geometry import Point
        out = []
        for p in polys(self.mats.get(key, EMPTY)):
            a, zb_, b, zt_ = p.bounds
            base = self.mats.get(base_key, EMPTY).intersection(box(a, self.zbot, b, 60))
            z0 = base.bounds[3] if not base.is_empty else zb_
            keep = p.intersection(box(a - 1, self.zbot, b + 1, z0))
            A = p.area - keep.area
            c = b - a
            lo, hi = 1e-3, 10 * c
            for _ in range(60):
                h = (lo + hi) / 2
                R = (c * c / 4 + h * h) / (2 * h)
                cap = Point((a + b) / 2, z0 + h - R).buffer(R, quad_segs=32).intersection(
                    box(a - 2 * R, z0, b + 2 * R, z0 + 2 * R + 1))
                if cap.area < A:
                    lo = h
                else:
                    hi = h
            out.append(unary_union([keep, cap]))
        if out:
            g = unary_union(out).difference(self.solid([k for k in self.mats if k != key]))
            self.set(key, g)
        return self

    def litho(self, mask, t=0.6, show=True):
        """Spin, expose, develop in one call (positive resist)."""
        self.spin_coat("pr", t)
        self.expose(mask)
        self.develop()
        self.overlay.exposure = False
        if not show:
            self.overlay.mask = None
        return self

    def add_void(self, g):
        self.voids = clean(unary_union([self.voids, g]))
        return self

    def flip(self):
        """Turn the wafer upside down (after bonding to a carrier wafer):
        z -> -z for every region; the old bottom becomes the new top."""
        from shapely.affinity import scale
        top = float(np.nanmax(self.top_profile()))
        f = lambda g: clean(scale(g, 1.0, -1.0, origin=(0, 0)))
        self.mats = {k: f(g) for k, g in self.mats.items()}
        self.dops = {k: f(g) for k, g in self.dops.items()}
        self.voids = f(self.voids) if not self.voids.is_empty else EMPTY
        self.zbot = -top
        new = []
        for t in self.tags:          # new Tag objects: snapshots share the old ones
            t = copy.copy(t)
            if t.which == "top":
                t.which = "bottom"
            elif t.which == "bottom":
                t.which = "top"
            else:
                t.which = -float(t.which)
            new.append(t)
        self.tags = new
        return self

    def top_of(self, key, agg="max"):
        h = self.top_profile(self.mats[key])
        return float(np.nanmax(h) if agg == "max" else np.nanmin(h))

    def anneal(self, diffuse: dict):
        si = self.silicon()
        for k, L in diffuse.items():
            if k in self.dops:
                g = self.dops[k].buffer(L, quad_segs=8)
                g = g.buffer(0.3 * L).buffer(-0.3 * L)  # smooth notches
                self.dops[k] = clean(g.intersection(si).simplify(0.004))
        return self

    # ---- implantation ----------------------------------------------------
    def implant(self, dop, rp, drp, text=None, straggle=0.3):
        """Ions enter each column at the top surface and lose range in each
        material according to STOPPING. Where the range ends inside Si, a
        doped band [Rp - dRp, Rp + dRp] is added to dopant region `dop`."""
        self.overlay.implant = text or dop
        xs = self.xs
        segs = {k: column_segments(g, xs, self.zbot - 1, 60) for k, g in self.mats.items()}
        boxes = []
        for i, x in enumerate(xs):
            col = sorted(((a, b, k) for k in segs for (a, b) in segs[k][i]), key=lambda s: -s[1])
            lo_r, hi_r = max(rp - drp, 0.0), rp + drp
            acc = 0.0
            for (a, b, k) in col:
                w = STOPPING.get(k, 1.0)
                th = (b - a) * w
                # portion of [lo_r, hi_r] inside this material
                s0, s1 = max(lo_r, acc), min(hi_r, acc + th)
                if s1 > s0 and k in SI_KEYS:
                    ztop = b - (s0 - acc) / w
                    zbot = b - (s1 - acc) / w
                    boxes.append(box(x - self.dx / 2, zbot, x + self.dx / 2, ztop))
                acc += th
                if acc >= hi_r:
                    break
        if boxes:
            g = unary_union(boxes)
            g = g.buffer(self.dx).buffer(-self.dx)
            if straggle:
                g = g.buffer(straggle * drp, quad_segs=6)
            g = clean(g.intersection(self.silicon()))
            self.dops[dop] = clean(unary_union([self.dops.get(dop, EMPTY), g]).simplify(0.004))
        return self

    def dope_layer(self, dop, g):
        self.dops[dop] = clean(unary_union([self.dops.get(dop, EMPTY), g]).intersection(self.silicon()))
        return self

    # ---- glass reflow ----------------------------------------------------
    def reflow(self, key, sigma=1.0, min_t=0.2):
        xs = self.xs
        h = self.top_profile()
        others = self.solid([k for k in self.mats if k != key])
        h_under = self.top_profile(others)
        hs = smooth(h, sigma / self.dx)
        top = np.maximum(hs, h_under + min_t)
        below = region_between(xs, np.full_like(xs, self.zbot - 1), top)
        g = unary_union([self.mats[key], self.air().intersection(below)]).intersection(below)
        self.set(key, g.difference(others))
        return self
