#!/usr/bin/env python3
"""Check that every step ID in steps.yaml has a doc section and a figure.

Usage:
    python scripts/check.py            # check docs and figures, all flows
    python scripts/check.py --figures  # figures only
    python scripts/check.py --flow A   # one flow only

Exit code 1 if anything is missing. Also checks that step IDs are unique and
that each flow doc lists its sections in the same order as steps.yaml.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_steps():
    with open(ROOT / "steps.yaml") as f:
        return yaml.safe_load(f)["flows"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--figures", action="store_true", help="check figures only")
    ap.add_argument("--docs", action="store_true", help="check docs only")
    ap.add_argument("--flow", action="append", help="restrict to flow(s)")
    args = ap.parse_args()
    check_figs = not args.docs
    check_docs = not args.figures

    flows = load_steps()
    errors: list[str] = []
    seen: set[str] = set()
    total = done_doc = done_fig = 0

    for key, flow in flows.items():
        ids = [s["id"] for s in flow["steps"]]
        for i in ids:
            if i in seen:
                errors.append(f"duplicate step id {i}")
            seen.add(i)
        if args.flow and key not in args.flow:
            continue
        total += len(ids)

        if check_figs:
            figdir = ROOT / flow["figdir"]
            for i in ids:
                if (figdir / f"{i}.svg").is_file():
                    done_fig += 1
                else:
                    errors.append(f"[{key}] missing figure {flow['figdir']}/{i}.svg")

        if check_docs:
            doc = ROOT / flow["doc"]
            text = doc.read_text() if doc.is_file() else ""
            found = re.findall(r"^### ([A-Za-z0-9_]+)[: ]", text, flags=re.M)
            for i in ids:
                if i in found:
                    done_doc += 1
                    if f"../figures/{key}/{i}.svg" not in text:
                        errors.append(f"[{key}] section {i} has no figure link")
                else:
                    errors.append(f"[{key}] missing doc section '### {i}: ...' in {flow['doc']}")
            order = [x for x in found if x in ids]
            if order != [x for x in ids if x in order]:
                errors.append(f"[{key}] doc sections out of order")

    if check_figs:
        print(f"figures: {done_fig}/{total}")
    if check_docs:
        print(f"doc sections: {done_doc}/{total}")
    for e in errors[:50]:
        print("ERROR", e)
    if len(errors) > 50:
        print(f"... and {len(errors) - 50} more errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
