"""Draw a Wafer snapshot to SVG/PNG with labels, legend, mask and arrows."""
from __future__ import annotations

from dataclasses import dataclass

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, PathPatch, Rectangle  # noqa: E402
from matplotlib.path import Path  # noqa: E402
from shapely.geometry import LineString  # noqa: E402

from .materials import DOPANT_ORDER, DOPANTS, SOLID_ORDER, SOLIDS  # noqa: E402
from .wafer import clean, polys  # noqa: E402

plt.rcParams.update({
    "svg.fonttype": "none",
    "svg.hashsalt": "xsection",
    "font.family": "DejaVu Sans",
    "hatch.linewidth": 0.5,
})

CREDIT = "© Zeyad"
ADDED = "#d6007e"
REMOVED = "#7a7a7a"
FONT = 7.5


@dataclass
class Frame:
    xmin: float
    xmax: float
    zmin: float
    zmax: float
    ve: float           # vertical exaggeration
    width_in: float = 12.0

    top_in: float = 0.85
    bottom_in: float = 0.75
    scale_len: float = 5.0
    scale_label: str = "5 µm"
    scale_note: str = ""

    def fig_size(self):
        ax_w = self.width_in * 0.96
        ax_h = ax_w * (self.zmax - self.zmin) * self.ve / (self.xmax - self.xmin)
        H = ax_h + self.top_in + self.bottom_in
        return self.width_in, H, ax_h


def _path(p):
    verts, codes = [], []
    for ring in [p.exterior, *p.interiors]:
        c = np.asarray(ring.coords)
        verts.append(c)
        codes += [Path.MOVETO] + [Path.LINETO] * (len(c) - 2) + [Path.CLOSEPOLY]
    return Path(np.concatenate(verts), codes)


def _fill(ax, g, m, z=1):
    g = g.simplify(0.004, preserve_topology=True)   # drawing only: smaller SVGs
    for p in polys(g):
        ax.add_patch(PathPatch(_path(p), facecolor=m.color, edgecolor=m.edge,
                               hatch=m.hatch or None, lw=0.4, zorder=z))


def _outline(ax, g, color, ls, lw=1.3, z=6, min_area=2e-3):
    for p in polys(g):
        if p.area < min_area:
            continue
        for ring in [p.exterior, *p.interiors]:
            c = np.asarray(ring.coords)
            ax.plot(c[:, 0], c[:, 1], color=color, ls=ls, lw=lw, zorder=z)


def _draw_lines(ax, g, color, ls, lw, min_len=0.05):
    drew = False
    parts = getattr(g, "geoms", [g])
    for ln in parts:
        if ln.is_empty or ln.length < min_len:
            continue
        c = np.asarray(ln.coords)
        ax.plot(c[:, 0], c[:, 1], color=color, ls=ls, lw=lw, zorder=6)
        drew = True
    return drew


def _arrows(ax, xs, ztop, zbot, color, lw=1.0):
    for x in xs:
        ax.annotate("", xy=(x, zbot), xytext=(x, ztop), zorder=8,
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                    mutation_scale=7, shrinkA=0, shrinkB=0))


def render(state, prev, meta: dict, fr: Frame, paths: list[str], dpi=110):
    W, H, axh = fr.fig_size()
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0.02, fr.bottom_in / H, 0.96, axh / H])
    ax.set_xlim(fr.xmin, fr.xmax)
    ax.set_ylim(fr.zmin, fr.zmax)
    ax.set_aspect(fr.ve)
    ax.axis("off")

    # ---- materials -------------------------------------------------------
    present = []
    for k in SOLID_ORDER:
        if k in state.mats:
            _fill(ax, state.mats[k], SOLIDS[k], z=1)
            present.append(SOLIDS[k])
    for k in DOPANT_ORDER:
        if k in state.dops:
            _fill(ax, state.dops[k], DOPANTS[k], z=2)
            present.append(DOPANTS[k])

    # ---- what changed in this step ---------------------------------------
    changed = removed_any = False
    if prev is not None and not state.overlay.nodiff:
        for store in ("mats", "dops"):
            cur, old = getattr(state, store), getattr(prev, store)
            for k in sorted(set(cur) | set(old)):
                a, b = cur.get(k), old.get(k)
                if a is not None and b is not None and a.equals(b):
                    continue
                # outline only the new boundary, not edges shared with the old region
                for g_new, g_old, color, ls in ((a, b, ADDED, "--"), (b, a, REMOVED, ":")):
                    if g_new is None:
                        continue
                    diff = clean(g_new.difference(g_old), 2e-3) if g_old is not None else g_new
                    if diff.is_empty:
                        continue
                    ln = diff.boundary
                    if g_old is not None:
                        ln = ln.difference(g_old.buffer(2e-3))
                    if _draw_lines(ax, ln, color, ls, 1.3 if color == ADDED else 1.2):
                        if color == ADDED:
                            changed = True
                        else:
                            removed_any = True

    x0, x1 = state.x0, state.x1
    top = np.nanmax(state.top_profile())
    ov = state.overlay

    # ---- mask plate and UV ----------------------------------------------
    if ov.mask is not None and not ov.implant and not ov.sputter:
        zp, hp = top + 0.9, 0.22
        ax.add_patch(Rectangle((x0, zp), x1 - x0, hp, facecolor="#e3f1fb",
                               edgecolor="#5a7d99", lw=0.6, zorder=7))
        for a, b in ov.mask.chrome:
            ax.add_patch(Rectangle((a, zp), b - a, hp, facecolor="#1f1f1f", lw=0, zorder=7))
        ax.text(x0 - 0.3, zp + hp / 2, f"Mask {ov.mask.number}", ha="right",
                va="center", fontsize=FONT, zorder=9)
        if ov.exposure:
            xs = np.arange(x0 + 0.6, x1, 1.1)
            _arrows(ax, xs, zp + hp + 0.9, zp + hp + 0.02, "#6a3d9a")
            clear = ov.mask.clear_intervals(x0, x1)
            prt = state.top_profile()
            for x in xs:
                if any(a + 0.15 < x < b - 0.15 for a, b in clear):
                    zt = np.interp(x, state.xs, prt)
                    _arrows(ax, [x], zp - 0.02, zt + 0.05, "#6a3d9a")
            ax.text(x0 - 0.3, zp + hp + 0.5, "UV light", ha="right", va="center",
                    fontsize=FONT, color="#6a3d9a")

    # ---- ion / plasma arrows --------------------------------------------
    for txt, color in ((ov.implant, "#b03a2e"), (ov.sputter, "#1f618d")):
        if txt:
            xs = np.arange(x0 + 0.6, x1, 1.1)
            _arrows(ax, xs, top + 1.6, top + 0.25, color)
            ax.text(x0 - 0.3, top + 1.0, txt, ha="right", va="center", linespacing=1.1,
                    fontsize=FONT, color=color, wrap=True)

    # ---- labels ----------------------------------------------------------
    _labels(fig, ax, state, fr)

    # ---- title, info, legend, scale -------------------------------------
    title = f"{meta['id'].replace('_', '/')}: {meta['name']}"
    if meta.get("implied"):
        title += "   (implied step)"
    fig.text(0.02, 1 - 0.12 / H, title, fontsize=13, fontweight="bold", va="top")
    info = [meta.get("flow", "")]
    if ov.mask is not None:
        info.append(f"Mask {ov.mask.number}: {ov.mask.name} ({ov.mask.field}, positive resist)")
    if ov.note:
        info.append(ov.note)
    fig.text(0.02, 1 - 0.45 / H, "   |   ".join(i for i in info if i),
             fontsize=8.5, va="top", color="#333333")

    zb = fr.zmin + 0.3
    L = fr.scale_len
    ax.plot([x0, x0 + L], [zb, zb], color="k", lw=2)
    ax.text(x0 + L / 2, zb + 0.12, fr.scale_label, ha="center", va="bottom", fontsize=FONT)
    ax.text(x0 + L + 0.6, zb, fr.scale_note or (f"vertical exaggeration x{fr.ve:g}; films thinner than ~0.1 µm "
            "drawn thicker than scale; schematic, not a simulation"),
            va="center", fontsize=FONT - 0.5, color="#555555")

    names = meta.get("names") or {}
    handles = [Patch(facecolor=m.color, edgecolor=m.edge, hatch=m.hatch or None,
                     label=names.get(m.key, m.name), lw=0.5) for m in present]
    if changed:
        handles.append(Line2D([], [], color=ADDED, ls="--", lw=1.3, label="added / changed this step"))
    if removed_any:
        handles.append(Line2D([], [], color=REMOVED, ls=":", lw=1.2, label="removed this step"))
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.0),
               ncol=meta.get("ncol") or 6, fontsize=7, frameon=False, handlelength=1.6, columnspacing=1.2)

    fig.text(0.985, 0.012, CREDIT, ha="right", va="bottom", fontsize=8.5,
             color="#555555", style="italic")

    for p in paths:
        fig.savefig(p, dpi=dpi, metadata={"Date": None} if p.endswith(".svg") else None)
    plt.close(fig)


def _labels(fig, ax, state, fr):
    ax.apply_aspect()
    fig.canvas.draw_idle()
    T = ax.transData
    pt_per_px = 72.0 / fig.dpi

    def px(x, z):
        return T.transform((x, z))

    inside, margin = [], []
    for t in state.tags:
        r = state.resolve_tag(t)
        if r is None:
            continue
        x, zb, zt, zc = r
        h_px = (px(x, zt)[1] - px(x, zb)[1])
        tw = len(t.text) * FONT * 0.56 / pt_per_px
        th = FONT * 1.35 / pt_per_px
        # horizontal extent of the region at mid-height
        g = state.mats.get(t.key) if t.kind == "mat" else state.dops.get(t.key)
        seg = None
        hit = g.intersection(LineString([(state.x0, zc), (state.x1, zc)]))
        for part in getattr(hit, "geoms", [hit]):
            if part.is_empty:
                continue
            xs_ = [c[0] for c in part.coords]
            if min(xs_) - 1e-6 <= x <= max(xs_) + 1e-6:
                seg = (min(xs_), max(xs_))
        fits = False
        if seg and t.inside and h_px >= th * 1.05:
            w_px = px(seg[1], zc)[0] - px(seg[0], zc)[0]
            if w_px >= tw * 1.08:
                fits = True
                cx_px = min(max(px(x, zc)[0], px(seg[0], zc)[0] + tw / 2 + 2),
                            px(seg[1], zc)[0] - tw / 2 - 2)
                bb = (cx_px - tw / 2, px(x, zc)[1] - th / 2, cx_px + tw / 2, px(x, zc)[1] + th / 2)
                if any(_overlap(bb, o[1]) for o in inside):
                    fits = False
                else:
                    inside.append((t, bb, cx_px))
        if not fits:
            margin.append((t, x, zc))

    inv = T.inverted()
    for t, bb, cx_px in inside:
        cx, cz = inv.transform((cx_px, (bb[1] + bb[3]) / 2))
        ax.text(cx, cz, t.text, ha="center", va="center", fontsize=FONT, zorder=10,
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.65))

    # margin labels, left and right, spread vertically without overlap
    mid = (state.x0 + state.x1) / 2
    th_data = (inv.transform((0, FONT * 1.45 / pt_per_px))[1] - inv.transform((0, 0))[1])
    for side in ("left", "right"):
        items = [m for m in margin if (m[1] < mid) == (side == "left")]
        items.sort(key=lambda m: -m[2])
        ys = [m[2] for m in items]
        lo, hi = fr.zmin + 0.9, fr.zmax - 0.2
        for i in range(len(ys)):
            ys[i] = min(ys[i], hi - i * 0)
            if i and ys[i] > ys[i - 1] - th_data:
                ys[i] = ys[i - 1] - th_data
        for i in range(len(ys) - 1, -1, -1):
            if ys[i] < lo + (len(ys) - 1 - i) * th_data:
                ys[i] = lo + (len(ys) - 1 - i) * th_data
            if i < len(ys) - 1 and ys[i] < ys[i + 1] + th_data:
                ys[i] = ys[i + 1] + th_data
        for (t, x, zc), y in zip(items, ys):
            if side == "left":
                xt, ha = state.x0 - 0.5, "right"
            else:
                xt, ha = state.x1 + 0.5, "left"
            ax.plot([xt, x], [y, zc], color="#333333", lw=0.5, zorder=9)
            ax.plot([x], [zc], marker="o", ms=2.2, color="#333333", zorder=9)
            ax.text(xt + (-0.1 if side == "left" else 0.1), y, t.text, ha=ha, va="center",
                    fontsize=FONT, zorder=10)


def _overlap(a, b):
    return not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])
