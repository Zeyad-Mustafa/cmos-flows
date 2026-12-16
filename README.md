# CMOS process flows A, B, C, D: step-by-step study repository

Four complete CMOS process flows explained step by step, from 1980s LOCOS to a 2020s gate-all-around nanosheet flow with backside power, with an original cross-section for **every** step (432 steps, 432 figures), drawn from one consistent geometric model.

| Flow | Era | Highlights | Steps | 

|---|---|---|---|
| [A: LOCOS](docs/flow-A-locos.md) | 1980s, 3 to 0.8 µm | LOCOS, N-well, poly gate, BPSG reflow, 1 Al layer | 60 |
| [B: STI](docs/flow-B-sti.md) | 1990s, 0.8 to 0.18 µm | STI + CMP, twin wells, LDD, TiSi2, W plugs, 4 Al-Cu layers | 56 |
| [C: SOI, Cu/low-k](docs/flow-C-soi-cu-lowk.md) | 2000s, ≤ 0.13 µm | SIMOX SOI, CoSi2, W local interconnect, 5-level Cu/low-k dual damascene, C4 bump | 197 |
| [D: GAA nanosheet, backside power](docs/flow-D-gaa-backside.md) | 2020s, 2 nm class | Si/SiGe superlattice, inner spacers, BDI, epi S/D, replacement high-k metal gate, self-aligned contacts, EUV, Cu/low-k, wafer bonding, backside contacts and power rails, Cu pillar | 119 |

Every step has the same sections: **Mask, What happens, Why, How (typical), Watch out, Q&A** (2 to 4 exam questions with answers). Primary reference for Flows A to C: H. Xiao, *Introduction to Semiconductor Manu facturing Technology*, 2nd ed., Ch. 14. Flow D follows published research papers and patents (listed on its page).

![Flow B animation](figures/B/flow-B.gif)
 
## Contents 

- `docs/`: [overview](docs/index.md), the four flow pages, [unit processes](docs/modules/index.md), [comparison A/B/C/D](docs/comparison.md), [masks](docs/masks.md), [glossary](docs/glossary.md), [worked calculations](docs/calculations.md), [question bank](docs/question-bank.md), [what came after Flow C](docs/today.md)
- `interactive/viewer.html`: step slider with figure + explanation (open in a browser from a checkout, or on the published site)
- `flashcards/anki.csv`: 924 cards (import into Anki: File, Import)
- `figures/<flow>/`: one SVG per step, PNG contact sheets, animated GIF per flow
- `xsection/`: the drawing package (shapely geometry + matplotlib rendering)
- `steps.yaml`: master list of all step IDs, used by the checks

## Build

Requires Python 3.10+.

```bash
uv venv && source .venv/bin/activate          # or python -m venv .venv
uv pip install -r requirements.txt
python scripts/build_figures.py               # all flows (about 15 to 20 min); or: build_figures.py A
python scripts/gen_masks.py                   # docs/masks.md
python scripts/gen_qbank.py                   # docs/question-bank.md + flashcards/anki.csv
python scripts/gen_viewer.py                  # interactive/viewer.html
python scripts/check.py                       # every step ID has a doc section and a figure
mkdocs serve                                  # local site at http://127.0.0.1:8000
```

## How the figures are made

`xsection` models the wafer as 2D shapely polygons, one region per material, plus dopant regions clipped to silicon. Each process step is a function that transforms the geometry:

| Operation | Model |
|---|---|
| deposit | conformal (buffer) and directional (vertical Minkowski sweep) components |
| spin_coat | liquid film with a partly smoothed top surface (resist, SOD, polyimide) |
| etch | anisotropic (column-wise, stops at any non-target material) or isotropic (growing front) |
| oxidize | thermal oxidation with 0.44 × thickness Si consumption, nitride masking, bird's beak, lifting of layers above |
| oxidize_conformal | thin oxide on exposed Si walls (trench liner, poly re-oxidation) |
| implant | per-column range through the stack with material stopping factors; doped band in Si |
| anneal | dopant diffusion |
| cmp | planar cut |
| reflow | surface smoothing (BPSG), circular-cap reflow (solder) |
| silicide / react | self-aligned silicide where metal touches Si |
| expose / develop | positive resist through a Mask (clear field / dark field) |

Rendering: one fixed colour and hatch per material, labels pinned to their layer, magenta dashed outline for what a step adds, grey dotted for what it removes, mask plate and UV or ion arrows where relevant. Vertical exaggeration ×3; films thinner than about 0.1 µm are drawn thicker than scale.

## Figures credit

All figures carry the credit **© Zeyad**.

## Licence

Code (`xsection/`, `scripts/`, `interactive/`): MIT. Text and figures (`docs/`, `figures/`, `flashcards/`): CC BY 4.0. See [LICENSE](LICENSE).

Explanations are written in our own words. Figures are original drawings, not copies of textbook figures. Numbers marked *typical* are ranges collected from the cited textbooks and sources.
