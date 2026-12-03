#!/usr/bin/env python3
"""Collect every step Q&A from the flow pages into docs/question-bank.md and
flashcards/anki.csv, and append 30 extra mixed exam questions."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = [("A", "flow-A-locos.md"), ("B", "flow-B-sti.md"), ("C", "flow-C-soi-cu-lowk.md"),
        ("D", "flow-D-gaa-backside.md")]
Q_RE = re.compile(r"^\s+\d+\.\s+\*(.+?)\*\s+(.+)$")
H_RE = re.compile(r"^### ([A-Za-z0-9_]+)[: ]\s*(?:\(.*?\):\s*)?(.*)$")

EXTRA = [
    ("Order these isolation schemes by achievable density and explain: LOCOS, STI, SOI + STI.",
     "LOCOS < STI < SOI + STI. LOCOS loses area to the bird's beak; STI has vertical walls; SOI adds full dielectric isolation underneath, so well spacing rules relax and junction areas shrink."),
    ("A process has 20 masks with 99.5 % yield each from lithography defects alone. What is the cumulative yield?",
     "0.995^20 ≈ 0.905, about 90 %. Defect density per layer compounds multiplicatively."),
    ("Why must the gate be formed before the source/drain implant in a self-aligned process, and which material makes that possible?",
     "The gate is the implant mask that defines the channel edge; it must exist first. Polysilicon (instead of Al) survives the high-temperature S/D anneal."),
    ("Name four steps in Flow C that would be impossible without CMP.",
     "STI planarization (C28), PMD planarization (C93), W plug/LI formation (C112), every Cu damascene level (C135, C157, ...)."),
    ("Compare the thermal budget limits after these steps: (a) Al deposition, (b) CoSi2 formation, (c) low-k deposition.",
     "(a) about 450 °C (hillocks, spiking); (b) about 700 to 850 °C (agglomeration, junction leakage); (c) about 400 to 450 °C (low-k stability, Cu stress)."),
    ("Explain why boron needs special care in every flow (give three effects).",
     "Light: deep channeling and long range; fast diffusion and transient enhanced diffusion; segregation into oxide (depletion at Si/SiO2 interfaces); penetration through thin gate oxide from p+ poly."),
    ("A student says 'dark field masks are for negative resist'. Correct the statement.",
     "Field type describes the mask (mostly chrome vs mostly clear), not the resist. Either resist tone can be used with either field; the required tone depends on whether resist must remain on the features or be removed there."),
    ("Why does Flow A need a channel-stop implant but Flow C does not?",
     "In Flow A a poly/metal line over LOCOS forms a parasitic field transistor that can invert the p-substrate; in Flow C the islands are separated by STI down to the BOX, so no silicon path exists between devices."),
    ("Rank the contact/via filling methods by the aspect ratio they can handle: sputtered Al, hot-Al reflow, W CVD, Cu ECP.",
     "Sputtered Al (low, below about 0.5 to 1) < hot-Al reflow (about 1) < W CVD (several) ≈ Cu ECP superfill (several)."),
    ("Why is a TiN layer used in three different roles in Flow B? Name the roles.",
     "Barrier/nucleation layer for W CVD (B29), ARC on top of Al-Cu (B30), and via etch stop / underlayer for EM (B30, B35)."),
    ("Compute the Si consumed by growing 0.5 µm LOCOS and the step height above the original surface.",
     "0.22 µm consumed; 0.28 µm above the original surface."),
    ("What are the three jobs of the nitride over source/drain regions in Flow C (C91)?",
     "Contact etch stop (borderless contacts), barrier against P and mobile ions from the PSG, and (from 90 nm) stress liner for mobility."),
    ("Why do LDD implants come before the spacer and the S/D implant after it?",
     "The LDD must reach under the gate edge; the deep, heavy S/D must be offset from the channel. The spacer, formed between the two implants, gives the offset."),
    ("Give two reasons why Flow C uses an a-Si gate deposition.",
     "Smoother surface and better gate CD control; less boron penetration along columnar grain boundaries (and lower deposition temperature)."),
    ("Which steps in Flow B use Mask 7, and why can they share it?",
     "B18/B19 (N-LDD) and B23 (N+ S/D); both implants go into the same NMOS regions, and the spacer (not the resist) makes the lateral difference."),
    ("Explain the difference between dishing and erosion in Cu CMP and one layout countermeasure for each.",
     "Dishing: wide Cu lines become concave; slot wide lines / max width rule. Erosion: dense arrays lose total thickness; density rules and dummy fill."),
    ("Why is hydrogen plasma used before barrier deposition on Cu vias but argon sputter on W contacts?",
     "Ar sputtering would redeposit Cu on bare low-k sidewalls (diffusion, leakage) and damage low-k; on W contacts redeposition is harmless. H2 reduces CuO chemically without sputtering."),
    ("Estimate the RC improvement from Al/SiO2 (3.3 µΩ·cm, k = 4) to Cu/low-k (2.2 µΩ·cm, k = 2.7).",
     "(2.2/3.3) × (2.7/4.0) ≈ 0.45: RC drops by about 55 %."),
    ("Why does a Ti salicide process use two anneals and a strip in between?",
     "Low-temperature RTP 1 forms C49 TiSi2 only on Si (no bridging over spacers); strip removes unreacted Ti; high-temperature RTP 2 converts to low-resistivity C54 safely."),
    ("What limits gate-oxide thinning, and what replaced SiO2 after Flow C?",
     "Direct tunneling leakage grows exponentially below about 2 nm; high-k dielectrics (HfO2-based) with metal gates replaced SiO2/SiON at the 45 nm node."),
    ("Calculate the peak concentration of a 2×10¹⁵ cm⁻² arsenic implant with ΔRp = 0.02 µm.",
     "Np = 2×10¹⁵/(2.507 × 2×10⁻⁶ cm) ≈ 4×10²⁰ cm⁻³ (above As solid solubility at many anneal temperatures)."),
    ("Why does the top metal in Flow B (Metal 4) differ from Metals 1 to 3? Give two differences.",
     "It is thicker (lower resistance for power) and fills Via 3 directly with Al instead of a W plug; it also carries the bond pads."),
    ("Name the step in each flow where the wafer is first planarized globally.",
     "Flow A: never (BPSG reflow is local). Flow B: STI CMP (B11). Flow C: STI CMP (C28)."),
    ("Why are well implants done through a screen oxide or pad stack and not on bare silicon?",
     "The screen protects the surface from implanter contamination and sputtered metals, randomizes ion directions to reduce channeling, and can be stripped with the damaged layer."),
    ("Describe self-aligned dual damascene (embedded hard mask) in three sentences.",
     "The via pattern is etched only into a thin SiC layer in the middle of the stack. The upper dielectric is then coated, and the trench is patterned on a flat surface. One etch forms the trench (stopping on SiC) and continues through the SiC holes to form the via, which is automatically confined to the trench."),
    ("Why do SOI S/D implants have to avoid amorphizing the whole silicon film?",
     "Solid-phase epitaxial regrowth needs a crystalline seed below; the BOX is amorphous, so a fully amorphized film regrows polycrystalline with high resistance."),
    ("What is the purpose of each layer in a Cr/Cu/Au UBM?",
     "Cr: adhesion and barrier; Cu: solder-wettable layer that forms intermetallics with Sn; Au: oxidation protection until reflow."),
    ("Why did BPSG reflow disappear from the PMD in Flow C?",
     "Its 800 to 900 °C budget would damage CoSi2 and shallow junctions; CMP provides better (global) planarity at low temperature."),
    ("Black's equation: by what factor does EM lifetime change if J doubles (n = 2) and temperature rises from 85 °C to 105 °C (Ea = 0.9 eV)?",
     "Current: 1/4. Temperature: exp[(0.9/8.617×10⁻⁵)(1/378 − 1/358)] = exp(−1.54) ≈ 0.21. Total ≈ 0.054: about 19 × shorter."),
    ("List the masks of Flow A in order and say which are critical.",
     "Active/LOCOS (critical), N-well, gate (most critical), n+ select, p+ select, contact (critical), metal (critical), plus the implied pad mask."),
]


def parse(path):
    out, step, title = [], None, ""
    for line in path.read_text().splitlines():
        h = H_RE.match(line)
        if h:
            step, title = h.group(1), h.group(2).strip()
            continue
        m = Q_RE.match(line)
        if m and step:
            out.append((step, title, m.group(1).strip(), m.group(2).strip()))
    return out


def main():
    md = ["# Question bank", "",
          "All step questions from the four flow pages (generated by `scripts/gen_qbank.py`), followed by 30 extra mixed exam questions. "
          "Answers are folded: click to reveal.", ""]
    rows = []
    for flow, fn in DOCS:
        qs = parse(ROOT / "docs" / fn)
        md += [f"## Flow {flow} ({len(qs)} questions)", ""]
        cur = None
        for step, title, q, a in qs:
            if step != cur:
                md += [f"### {step}: {title}", ""]
                cur = step
            md += [f"**Q.** {q}", "", f"<details><summary>Answer</summary>{a}</details>", ""]
            rows.append((q, a, f"flow{flow} {step}"))
    md += ["## 30 extra mixed exam questions", ""]
    for i, (q, a) in enumerate(EXTRA, 1):
        md += [f"**{i}.** {q}", "", f"<details><summary>Answer</summary>{a}</details>", ""]
        rows.append((q, a, "mixed"))
    (ROOT / "docs" / "question-bank.md").write_text("\n".join(md) + "\n")
    with open(ROOT / "flashcards" / "anki.csv", "w", newline="") as f:
        f.write("#separator:Comma\n#html:false\n#columns:Front,Back,Tags\n")
        w = csv.writer(f, lineterminator="\n")
        for r in rows:
            w.writerow(r)
    print(f"{len(rows)} questions ({len(EXTRA)} extra)")


if __name__ == "__main__":
    main()
