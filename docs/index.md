# CMOS process flows A, B, C, D: a step-by-step study guide

This site explains four complete CMOS process flows step by step, with a redrawn cross-section for every step (432 steps, 432 figures). The figures are generated from one geometric model (`xsection/`), so every layer in every picture is consistent with the steps before it.

| Flow | Era | Node | Key technologies | Steps | Masks |
|---|---|---|---|---|---|
| [A: LOCOS](flow-A-locos.md) | 1980s | 3 to 0.8 µm | LOCOS, N-well, poly gate, BPSG reflow, 1 Al layer | 60 | 7 (+ pad) |
| [B: STI](flow-B-sti.md) | 1990s | 0.8 to 0.18 µm | epi, twin wells, STI + CMP, LDD/spacer, TiSi2, W plugs, 4 Al-Cu layers | 56 | 18 |
| [C: SOI, Cu/low-k](flow-C-soi-cu-lowk.md) | 2000s | 0.13 µm and below | SIMOX SOI, CoSi2, W local interconnect, 5-level Cu/low-k dual damascene, C4 bump | 197 | 23 in this drawing |
| [D: GAA nanosheet, backside power](flow-D-gaa-backside.md) | 2020s | 2 nm class | Si/SiGe superlattice, inner spacers, BDI, epi S/D, replacement high-k metal gate, self-aligned contacts, EUV, wafer bonding, backside power rails, Cu pillar | 119 | 14 numbered in this drawing |

Primary reference for Flows A to C: H. Xiao, *Introduction to Semiconductor Manufacturing Technology*, 2nd ed., Ch. 14, which contains these three flows. Flow D follows published research papers and patents, listed on its page. Explanations are written in our own words; figures are original drawings.

## How to use this guide

1. Read a flow page from top to bottom. Each step has the same headings: **Mask, What happens, Why, How (typical), Watch out, Q&A**.
2. In each figure, magenta dashed lines mark what was **added or changed** in that step, grey dotted lines what was **removed**.
3. Look up unit processes in [modules](modules/index.md), terms in the [glossary](glossary.md), and every reticle in [masks](masks.md).
4. Practise with the [calculations](calculations.md) and the [question bank](question-bank.md); the [interactive viewer](../interactive/viewer.html) shows the steps with a slider.
5. [comparison.md](comparison.md) puts the four flows side by side; [today.md](today.md) covers what came after Flow C.

## How the flows evolved

**1980s (Flow A).** Isolation by LOCOS limited density (bird's beak). One N-well in a p-substrate, an n+ poly gate, self-aligned S/D implants, BPSG reflow for smoothing, one Al-Cu-Si layer. Topography was handled by flowing glass, not by polishing.

**1990s (Flow B).** Shrinking below 0.5 µm needed: STI (no bird's beak; needs CMP), twin wells on epitaxial wafers (latch-up), LDD and spacers (hot carriers), silicide (resistance of narrow S/D and gates), W plugs (small contacts that sputtered Al cannot fill), and CMP of every dielectric so that DUV lithography stays in focus. Interconnect grew to four Al-Cu levels.

**2000s (Flow C).** Interconnect RC delay began to dominate: copper (lower resistivity, better electromigration) and low-k dielectrics, patterned by dual damascene because Cu cannot be plasma-etched. Transistors moved to SOI for lower capacitance, CoSi2 replaced TiSi2 (narrow-line effect), and chips were packaged face-down with solder bumps (area-array I/O).

**2020s (Flow D).** The transistor became a stack of nanosheets with the gate all around, built by replacing a dummy gate and sacrificial SiGe layers; source/drain is grown by in-situ doped epitaxy; contacts are self-aligned; EUV prints the critical layers; and power is delivered from the back of the wafer after bonding it to a carrier and removing the substrate.

**After Flow C, in detail.** High-k/metal gates, strain engineering, FinFETs and gate-all-around nanosheets, EUV lithography, cobalt and ruthenium wiring, backside power delivery, and hybrid bonding ([today.md](today.md)).

## Drawing conventions

- Horizontal scale in µm (5 µm bar in each figure); vertical exaggeration ×3; films thinner than about 0.1 µm are drawn thicker than scale.
- One colour and hatch per material in all flows (legend in each figure).
- NMOS left, PMOS right, isolation between; masks drawn above the wafer at lithography steps, ion arrows at implant steps.
- Every figure carries the credit "© Zeyad".
- Numbers marked *typical* are ranges, not single values; sources are cited per step.
