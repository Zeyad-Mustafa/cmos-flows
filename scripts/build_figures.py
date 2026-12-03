#!/usr/bin/env python3
"""Build every cross-section figure from the xsection model.

    python scripts/build_figures.py            # all flows
    python scripts/build_figures.py A          # one flow
    python scripts/build_figures.py A --only A11 A12

Outputs per flow: figures/<F>/<ID>.svg, figures/<F>/png/<ID>.png,
figures/<F>/contact-sheet.png, figures/<F>/flow-<F>.gif
"""
from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from xsection.render import Frame, render  # noqa: E402
from xsection.wafer import Overlay  # noqa: E402

MODULES = {"A": "xsection.flows.flow_a", "B": "xsection.flows.flow_b",
           "C": "xsection.flows.flow_c", "D": "xsection.flows.flow_d"}


def run_flow(key):
    mod = importlib.import_module(MODULES[key])
    w = mod.make_wafer()
    states = []
    for sid in mod.build(w):
        w.heal()
        w.prune_tags()
        states.append((sid, w.snapshot()))
        w.overlay = Overlay()
    return mod, states


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("flows", nargs="*", default=["A", "B", "C", "D"])
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--ve", type=float, default=3.0)
    args = ap.parse_args()
    meta_all = yaml.safe_load(open(ROOT / "steps.yaml"))["flows"]

    for key in args.flows:
        try:
            mod, states = run_flow(key)
        except ModuleNotFoundError:
            print(f"flow {key}: no module yet, skipped")
            continue
        steps = {s["id"]: s for s in meta_all[key]["steps"]}
        got = [sid for sid, _ in states]
        expected = list(steps)
        if got != expected:
            missing = [s for s in expected if s not in got]
            extra = [s for s in got if s not in steps]
            print(f"flow {key}: step mismatch; missing={missing[:10]} extra={extra[:10]}")
        out = ROOT / "figures" / key
        (out / "png").mkdir(parents=True, exist_ok=True)

        tops = [np.nanmax(st.top_profile()) for _, st in states]
        s0 = states[0][1]
        prev = None
        pngs = []
        for (sid, st), top in zip(states, tops):
            # same horizontal scale and same bottom for every step; the
            # frame height follows the stack so early steps are not mostly empty
            mg = getattr(mod, "MARGIN", 6.5)
            fr = Frame(xmin=s0.x0 - mg, xmax=s0.x1 + mg, zmin=st.zbot - 0.8,
                       zmax=max(top + 2.4, st.zbot + 5.0), ve=getattr(mod, "VE", args.ve))
            fr.bottom_in = getattr(mod, "BOTTOM_IN", fr.bottom_in)
            if hasattr(mod, "SCALE"):
                fr.scale_len, fr.scale_label, fr.scale_note = mod.SCALE
            if not args.only or sid in args.only:
                meta = dict(id=sid, name=steps.get(sid, {}).get("name", sid),
                            implied=steps.get(sid, {}).get("implied", False),
                            flow=mod.FLOW, names=getattr(mod, "NAMES", None),
                            ncol=getattr(mod, "LEGEND_NCOL", None))
                render(st, prev, meta, fr, [str(out / f"{sid}.svg"), str(out / "png" / f"{sid}.png")])
                print("drew", sid, flush=True)
            pngs.append(out / "png" / f"{sid}.png")
            prev = st
        if not args.only:
            per = 50   # keep each sheet under ~8000 px tall
            for old in out.glob("contact-sheet*.png"):
                old.unlink()
            if len(pngs) <= 60:
                contact_sheet(pngs, out / "contact-sheet.png")
            else:
                for n in range(0, len(pngs), per):
                    contact_sheet(pngs[n:n + per], out / f"contact-sheet-{n // per + 1}.png")
            gif(pngs, out / f"flow-{key}.gif")


def _bottom_aligned(ims, width):
    ims = [im.resize((width, int(im.height * width / im.width)), Image.LANCZOS) for im in ims]
    H = max(im.height for im in ims)
    out = []
    for im in ims:
        c = Image.new("RGB", (width, H), "white")
        c.paste(im, (0, H - im.height))
        out.append(c)
    return out


def contact_sheet(pngs, path, cols=5, tw=560):
    ims = _bottom_aligned([Image.open(p).convert("RGB") for p in pngs], tw)
    th = ims[0].height
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), "white")
    d = ImageDraw.Draw(sheet)
    for i, im in enumerate(ims):
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + tw - 1, y + th - 1], outline="#bbbbbb")
    sheet.save(path, optimize=True)


def gif(pngs, path, width=900):
    ims = _bottom_aligned([Image.open(p).convert("RGB") for p in pngs], width)
    frames = [im.convert("P", palette=Image.ADAPTIVE, colors=128) for im in ims]
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=1100,
                   loop=0, optimize=True)


if __name__ == "__main__":
    main()
