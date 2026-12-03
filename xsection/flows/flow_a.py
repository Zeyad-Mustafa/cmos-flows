"""Flow A: early CMOS with LOCOS isolation (1980s, 7 masks, 1 metal).

Layout (x in um): NMOS on the left in the p-substrate, PMOS on the right in
the N-well, LOCOS field oxide between them and at both edges, and a bond-pad
region on field oxide at the far right (on a real die the pads sit at the
chip edge; it is drawn here so the pad opening of A60 is visible).

Drawn thicknesses (drawing units ~ um; thin films enlarged). Typical real
ranges are given in the docs with sources.
"""
from ..wafer import Mask, Wafer

FLOW = "Flow A: early CMOS with LOCOS (1980s)"
X0, X1 = 0.0, 30.0

ACTIVE_N = (2.0, 10.5)
ACTIVE_P = (13.5, 22.0)
NWELL = (12.0, 23.5)
GATE_N = (5.6, 7.2)
GATE_P = (17.0, 18.6)
POLY_LI = (11.2, 12.8)           # poly local interconnect on field oxide
CONTACTS = [(2.8, 4.2), (8.4, 9.8), (14.4, 15.8), (19.8, 21.2)]
METAL = [(1.6, 5.2), (7.6, 16.6), (18.9, 22.6), (24.0, 29.0)]
PAD_OPEN = (24.8, 28.2)

T = dict(pad=0.08, nit=0.15, pr=0.9, locos=0.7, screen=0.06, sac=0.06,
         gox=0.06, poly=0.4, bnit=0.1, bpsg=0.8, al=0.9, usg=0.45, pnit=0.5)

M1 = Mask("1", "LOCOS / active area", [ACTIVE_N, ACTIVE_P], "clear field")
M2 = Mask("2", "N-well", [(X0, NWELL[0]), (NWELL[1], X1)], "dark field")
M3 = Mask("3", "gate and local interconnect", [GATE_N, POLY_LI, GATE_P], "clear field")
M4 = Mask("4", "n-source/drain", [(12.0, X1)], "dark field")
M5 = Mask("5", "p-source/drain", [(X0, 12.0), (NWELL[1], X1)], "dark field")
_holes = sorted(CONTACTS)
M6 = Mask("6", "contact", [(X0, _holes[0][0])] +
          [(a[1], b[0]) for a, b in zip(_holes, _holes[1:])] + [(_holes[-1][1], X1)],
          "dark field")
M7 = Mask("7", "metal", METAL, "clear field")
M8 = Mask("8*", "bond pad (implied)", [(X0, PAD_OPEN[0]), (PAD_OPEN[1], X1)], "dark field")


def make_wafer():
    return Wafer(X0, X1, zbot=-2.2)


def build(w: Wafer):
    gn = sum(GATE_N) / 2
    gp = sum(GATE_P) / 2

    w.tag("p-type Si substrate", "mat", "si", 6.0, "bottom")
    w.note("RCA clean (SC-1, SC-2) + dilute HF; no layer change")
    yield "A1"
    w.oxidize(T["pad"])
    w.tag("Pad oxide", "mat", "oxide", 6.0)
    w.note("Thin thermal SiO2 cushions nitride stress")
    yield "A2"
    w.deposit("nitride", T["nit"])
    w.tag("Si3N4 (oxidation mask)", "mat", "nitride", 6.0)
    yield "A3"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "A4"
    w.show_mask(M1)
    w.note("Mask aligned over the wafer; nothing exposed yet")
    yield "A5"
    w.expose(M1)
    w.tag("Exposed resist", "mat", "pr_x", 12.0)
    yield "A6"
    w.develop()
    w.note("Developer dissolves exposed resist; resist stays over active areas")
    yield "A7"
    w.etch("nitride", 0.25)
    w.note("Dry etch nitride, stop on pad oxide")
    yield "A8"
    w.strip("pr")
    yield "A9"
    w.implant("chstop", 0.14, 0.07, "B+ channel-stop\nimplant")
    w.tag("p+ channel stop", "dop", "chstop", 1.0)
    w.note("Nitride + pad oxide block the ions over active areas")
    yield "A10"
    w.oxidize(T["locos"], bird_beak=0.9, diffuse={"chstop": 0.25})
    w.tag("Field oxide (LOCOS)", "mat", "oxide", 12.0)
    w.tag("Bird's beak", "mat", "oxide", ACTIVE_P[1] - 0.35, inside=False)
    w.note("Wet oxidation; Si consumed = 0.44 x oxide thickness; nitride edge lifts")
    yield "A11"
    w.strip("nitride")
    w.etch("oxide", T["pad"] + 0.02, "iso")
    w.untag("Pad oxide", "Si3N4 (oxidation mask)", "Bird's beak")
    w.note("Hot H3PO4 strips nitride; HF strips pad oxide (LOCOS thins slightly)")
    yield "A12"
    w.oxidize(T["screen"])
    w.tag("Screen oxide", "mat", "oxide", 6.0)
    yield "A13"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "A14"
    w.show_mask(M2)
    yield "A15"
    w.expose(M2)
    w.tag("Exposed resist", "mat", "pr_x", 18.0)
    yield "A16"
    w.develop()
    yield "A17"
    w.implant("nwell", 0.25, 0.12, "P+ (phosphorus)\nN-well implant")
    w.tag("N-well (as implanted)", "dop", "nwell", 18.0)
    w.note("Resist blocks the NMOS side; thick LOCOS also blocks most ions")
    yield "A18"
    w.strip("pr")
    yield "A19"
    w.anneal({"nwell": 1.5, "chstop": 0.08})
    w.untag("N-well (as implanted)")
    w.tag("N-well", "dop", "nwell", 18.0, "bottom")
    w.note("Long high-temperature drive-in spreads the well vertically and laterally")
    yield "A20"
    w.etch("oxide", T["screen"] + 0.02, "iso")
    w.untag("Screen oxide")
    yield "A21"
    w.oxidize(T["sac"])
    w.tag("Sacrificial oxide", "mat", "oxide", 6.0)
    w.note("Grows into damaged / Kooi-nitride surface so it can be removed")
    yield "A22"
    w.etch("oxide", T["sac"] + 0.02, "iso")
    w.untag("Sacrificial oxide")
    yield "A23"
    w.oxidize(T["gox"])
    w.tag("Gate oxide", "mat", "oxide", 4.2)
    yield "A24"
    w.deposit("poly", T["poly"])
    w.tag("Polysilicon", "mat", "poly", 6.0)
    yield "A25"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "A26"
    w.show_mask(M3)
    yield "A27"
    w.expose(M3)
    w.tag("Exposed resist", "mat", "pr_x", 9.0)
    yield "A28"
    w.develop()
    yield "A29"
    w.etch("poly", 0.7)
    w.untag("Polysilicon")
    w.tag("Poly gate (NMOS)", "mat", "poly", gn)
    w.tag("Poly gate (PMOS)", "mat", "poly", gp)
    w.tag("Poly interconnect", "mat", "poly", sum(POLY_LI) / 2)
    w.note("Anisotropic dry etch, stops on thin gate oxide")
    yield "A30"
    w.strip("pr")
    yield "A31"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "A32"
    w.show_mask(M4)
    yield "A33"
    w.expose(M4)
    w.tag("Exposed resist", "mat", "pr_x", 6.0)
    yield "A34"
    w.develop()
    yield "A35"
    w.implant("nplus", 0.09, 0.07, "As+ or P+\nn+ S/D implant")
    w.tag("n+ source", "dop", "nplus", 3.5)
    w.tag("n+ drain", "dop", "nplus", 9.1)
    w.note("Self-aligned: gate poly and LOCOS mask the channel and field")
    yield "A36"
    w.strip("pr")
    yield "A37"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "A38"
    w.expose(M5)
    w.tag("Exposed resist", "mat", "pr_x", 18.0)
    yield "A39"
    w.develop()
    yield "A40"
    w.implant("pplus", 0.10, 0.08, "B+ (boron)\np+ S/D implant")
    w.tag("p+ drain", "dop", "pplus", 15.1)
    w.tag("p+ source", "dop", "pplus", 20.4)
    yield "A41"
    w.strip("pr")
    yield "A42"
    w.anneal({"nplus": 0.15, "pplus": 0.18})
    w.note("Activates dopants and repairs implant damage; junctions deepen slightly")
    yield "A43"
    w.deposit("nitride", T["bnit"])
    w.tag("Barrier nitride", "mat", "nitride", 4.6, 0.3)
    w.note("Blocks B and P diffusing from BPSG into the S/D regions")
    yield "A44"
    w.deposit("bpsg", T["bpsg"], conformality=0.9)
    w.tag("BPSG", "mat", "bpsg", 4.2)
    yield "A45"
    w.reflow("bpsg", sigma=1.0)
    w.note("Heated ~850 to 950 °C: glass flows and smooths the topography")
    yield "A46"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "A47"
    w.expose(M6)
    w.tag("Exposed resist", "mat", "pr_x", 3.5)
    yield "A48"
    w.develop()
    yield "A49"
    w.etch("bpsg", 0.3, "iso")
    w.etch(["bpsg", "nitride", "oxide"], 1.8)
    w.note("Short wet etch, then dry etch: 'wine-glass' contact for better metal coverage")
    yield "A50"
    w.strip("pr")
    yield "A51"
    w.deposit("alcu", T["al"], conformality=0.6)
    w.tag("Al-Cu-Si", "mat", "alcu", 12.0)
    w.note("Sputtered (PVD): thinner on contact sidewalls than on flat tops")
    yield "A52"
    w.spin_coat("pr", T["pr"])
    w.tag("Photoresist", "mat", "pr", 12.0)
    yield "A53"
    w.expose(M7)
    w.tag("Exposed resist", "mat", "pr_x", 6.2)
    yield "A54"
    w.develop()
    yield "A55"
    w.etch("alcu", 1.8)
    w.untag("Al-Cu-Si")
    w.tag("Metal: VSS", "mat", "alcu", 1.9)
    w.tag("Metal: output", "mat", "alcu", 12.0)
    w.tag("Metal: VDD", "mat", "alcu", 22.2)
    w.tag("Metal: bond pad", "mat", "alcu", 26.5)
    w.note("Cl-based dry etch, stops on BPSG")
    yield "A56"
    w.strip("pr")
    yield "A57"
    w.deposit("usg", T["usg"], conformality=0.8)
    w.tag("USG (passivation 1)", "mat", "usg", 12.0)
    yield "A58"
    w.deposit("nitride", T["pnit"], conformality=0.8)
    w.tag("Nitride (passivation 2)", "mat", "nitride", 12.0, "top")
    w.note("PECVD nitride: moisture and sodium barrier, scratch protection")
    yield "A59"
    w.spin_coat("pr", T["pr"])
    w.expose(M8)
    w.develop()
    w.etch(["nitride", "usg"], 1.6)
    w.strip("pr")
    w.overlay.mask = None
    w.untag("Metal: bond pad")
    w.tag("Bond pad (open Al)", "mat", "alcu", 26.5)
    w.note("Mask, etch nitride + USG over the pad, strip resist (shown after strip)")
    yield "A60"
