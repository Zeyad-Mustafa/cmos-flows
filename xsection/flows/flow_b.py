"""Flow B: CMOS with STI, twin wells, Ti salicide, W plugs, 4-level Al-Cu
(1990s, 0.8 to 0.18 um, 18 masks).

Layout (x in um): NMOS in the P-well on the left, PMOS in the N-well on the
right, shallow trench isolation (STI) between them and at both edges. The
right half of Metal 4 is drawn as the bond pad. Lateral sizes are schematic
(gate length drawn 0.6 um so that it stays visible next to 4 metal levels).
"""
from shapely.geometry import box

from ..wafer import Mask, Wafer

FLOW = "Flow B: CMOS with STI, salicide, W plugs, 4-level Al-Cu (1990s)"
X0, X1 = 0.0, 20.0

ACT_N = (1.2, 8.6)
ACT_P = (11.4, 18.8)
WELL_EDGE = 10.0
GATE_N = (4.6, 5.2)
GATE_P = (14.8, 15.4)
POLY_LI = (9.6, 10.4)
CONT = [(2.3, 2.9), (6.9, 7.5), (12.5, 13.1), (17.1, 17.7)]
M1 = [(1.9, 3.3), (6.5, 13.5), (16.7, 18.1)]
V1 = [(2.35, 2.85), (9.75, 10.25), (17.15, 17.65)]
M2 = [(1.8, 3.4), (9.0, 11.0), (16.6, 18.2)]
V2 = V1
M3 = [(1.6, 3.6), (8.8, 11.2), (16.4, 18.4)]
V3 = [(2.2, 3.0), (9.6, 10.4), (17.0, 17.8)]
M4 = [(0.8, 4.6), (7.6, 12.4), (14.0, 19.6)]
PAD = (15.0, 18.8)

T = dict(pad=0.04, nit=0.15, pr=0.6, trench=0.45, liner=0.04, gox=0.04,
         poly=0.25, spacer=0.15, pmd_nit=0.05, bpsg=0.9, tin=0.04, w=0.35,
         al=0.5, arc=0.05, imd1=0.35, imd_etch=0.15, imd2=1.0, imd_over=0.55,
         pusg=0.35, pnit=0.5, al4=0.8)


def dark(number, name, holes):
    h = sorted(holes)
    chrome = [(X0, h[0][0])] + [(a[1], b[0]) for a, b in zip(h, h[1:])] + [(h[-1][1], X1)]
    return Mask(number, name, [c for c in chrome if c[1] > c[0]], "dark field")


MK = {
    1: Mask("1", "N-well", [(X0, WELL_EDGE)], "dark field"),
    2: Mask("2", "P-well", [(WELL_EDGE, X1)], "dark field"),
    3: Mask("3", "STI (active area)", [ACT_N, ACT_P], "clear field"),
    4: Mask("4", "N-channel VT adjust", [(WELL_EDGE, X1)], "dark field"),
    5: Mask("5", "P-channel VT adjust", [(X0, WELL_EDGE)], "dark field"),
    6: Mask("6", "gate and local interconnect", [GATE_N, POLY_LI, GATE_P], "clear field"),
    7: Mask("7", "N-channel LDD (reused for N S/D)", [(WELL_EDGE, X1)], "dark field"),
    8: Mask("8", "P-channel LDD", [(X0, WELL_EDGE)], "dark field"),
    9: Mask("9", "P-channel source/drain", [(X0, WELL_EDGE)], "dark field"),
    10: dark("10", "contact", CONT),
    11: Mask("11", "Metal 1", M1, "clear field"),
    12: dark("12", "Via 1", V1),
    13: Mask("13", "Metal 2", M2, "clear field"),
    14: dark("14", "Via 2", V2),
    15: Mask("15", "Metal 3", M3, "clear field"),
    16: dark("16", "Via 3", V3),
    17: Mask("17", "Metal 4", M4, "clear field"),
    18: dark("18", "bonding pad", [PAD]),
}


def make_wafer():
    w = Wafer(X0, X1, zbot=-1.6)
    w.mats["si"] = box(X0, -1.6, X1, -0.8)
    return w


def metal_stack(w, al):
    w.deposit("titin", T["tin"], 0.6)
    w.deposit("alcu", al, 0.6)
    w.deposit("titin", T["arc"], 0.6)


def w_plug(w, stop_key):
    w.deposit("titin", T["tin"], 0.9)
    w.deposit("w", T["w"], 1.0)
    z = w.top_of(stop_key, "min") if stop_key == "bpsg" else w.top_of(stop_key, "max")
    w.cmp(z)
    return z


def imd(w, metal_top):
    w.deposit("usg", T["imd1"], 0.7)
    w.etch("usg", T["imd_etch"])
    w.deposit("usg", T["imd2"], 0.7)
    w.cmp(metal_top + T["imd_over"])


def build(w: Wafer):
    gn, gp = sum(GATE_N) / 2, sum(GATE_P) / 2

    # ---------------- wafer, wells ----------------
    w.deposit("si", 0.8)
    w.dope_layer("pepi", box(X0, -0.8, X1, 0.0))
    w.tag("P-wafer (substrate)", "mat", "si", 5.0, "bottom")
    w.tag("P-epi", "dop", "pepi", 5.0)
    w.note("Single-crystal p-type Si grown on the wafer (CVD epitaxy, ~1000 to 1150 °C)")
    yield "B1"
    w.oxidize(T["pad"])
    w.deposit("nitride", T["nit"])
    w.tag("Pad oxide", "mat", "oxide", 5.0)
    w.tag("Nitride", "mat", "nitride", 5.0)
    w.note("Thin films that the well implants pass through")
    yield "B1a"
    w.litho(MK[1], T["pr"] * 1.6)
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B2"
    w.implant("nwell", 0.55, 0.25, "P+ (phosphorus)\nN-well implant")
    w.tag("N-well (as implanted)", "dop", "nwell", 15.0)
    w.overlay.mask = MK[1]
    yield "B3"
    w.strip("pr")
    w.litho(MK[2], T["pr"] * 1.6)
    w.tag("Photoresist", "mat", "pr", 15.0)
    w.note("Previous resist stripped first")
    yield "B4"
    w.implant("pwell", 0.45, 0.22, "B+ (boron)\nP-well implant")
    w.tag("P-well (as implanted)", "dop", "pwell", 5.0)
    w.overlay.mask = MK[2]
    yield "B5"
    w.strip("pr", "nitride")
    w.etch(["oxide"], T["pad"] + 0.01, "iso")
    w.anneal({"nwell": 0.35, "pwell": 0.35})
    w.untag("Pad oxide", "Nitride", "N-well (as implanted)", "P-well (as implanted)", "P-epi")
    w.tag("N-well", "dop", "nwell", 15.0, "bottom")
    w.tag("P-well", "dop", "pwell", 5.0, "bottom")
    w.note("Strip resist, nitride, pad oxide; anneal drives in the twin wells")
    yield "B6"

    # ---------------- STI ----------------
    w.oxidize(T["pad"])
    w.deposit("nitride", T["nit"])
    w.tag("Pad oxide", "mat", "oxide", 5.0)
    w.tag("Nitride", "mat", "nitride", 5.0)
    yield "B7"
    w.litho(MK[3], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B8"
    w.etch("nitride", 0.2)
    w.etch("oxide", 0.06)
    w.etch("si", T["trench"])
    w.tag("Trench", "mat", "pr", 5.0)
    w.untag("Trench")
    w.note("Dry etch: nitride, pad oxide, then ~0.3 to 0.5 um Si trench")
    yield "B9"
    w.strip("pr")
    w.oxidize_conformal(T["liner"])
    w.tag("Liner oxide", "mat", "oxide", 10.0, "bottom")
    w.untag("Photoresist")
    w.note("Resist stripped; thin thermal oxide rounds trench corners and repairs etch damage")
    yield "B9a"
    w.deposit("usg", 0.75, conformality=0.35)
    w.tag("HDP USG", "mat", "usg", 10.0)
    w.note("HDP-CVD: simultaneous deposition and Ar sputtering fills the trench bottom-up")
    yield "B10"
    w.cmp(w.top_of("nitride"))
    w.untag("Liner oxide")
    w.note("CMP removes USG down to the nitride (stop layer)")
    yield "B11"
    w.strip("nitride")
    w.etch(["oxide", "usg"], T["pad"] + 0.02, "iso")
    w.untag("Pad oxide", "Nitride", "HDP USG")
    w.tag("STI oxide", "mat", "usg", 10.0)
    w.note("Hot H3PO4 removes nitride, HF removes pad oxide; STI top stands a little above Si")
    yield "B12"

    # ---------------- VT, gate ----------------
    w.oxidize(0.03, blockers=("usg", "nitride"))
    w.litho(MK[4], T["pr"])
    w.implant("vtn", 0.05, 0.04, "NMOS VT adjust\n(B+ typical;\nslide: P+)")
    w.overlay.mask = MK[4]
    w.tag("Photoresist", "mat", "pr", 15.0)
    w.tag("NMOS VT adjust", "dop", "vtn", 3.6, inside=False)
    w.note("Thin screen oxide grown first (implied)")
    yield "B13"
    w.strip("pr")
    w.litho(MK[5], T["pr"])
    w.implant("vtp", 0.05, 0.04, "PMOS VT adjust\n(species depends\non gate doping;\nslide: B+)")
    w.overlay.mask = MK[5]
    w.tag("Photoresist", "mat", "pr", 5.0)
    w.tag("PMOS VT adjust", "dop", "vtp", 16.6, inside=False)
    yield "B14"
    w.strip("pr")
    w.etch("oxide", 0.05, "iso")
    w.oxidize(T["gox"], blockers=("usg", "nitride"))
    w.deposit("poly", T["poly"])
    w.untag("Photoresist")
    w.tag("Gate oxide", "mat", "oxide", 3.6)
    w.tag("Polysilicon", "mat", "poly", 3.6)
    w.note("Screen oxide stripped; gate oxide grown; LPCVD poly deposited")
    yield "B15"
    w.litho(MK[6], T["pr"])
    w.tag("Photoresist", "mat", "pr", gn)
    yield "B16"
    w.etch("poly", 0.4)
    w.strip("pr")
    w.untag("Polysilicon", "Photoresist")
    w.tag("Poly gate (NMOS)", "mat", "poly", gn)
    w.tag("Poly gate (PMOS)", "mat", "poly", gp)
    w.tag("Poly local interconnect", "mat", "poly", 10.0)
    yield "B17"

    # ---------------- LDD, spacer, S/D ----------------
    w.litho(MK[7], T["pr"])
    w.tag("Photoresist", "mat", "pr", 15.0)
    yield "B18"
    w.implant("nminus", 0.03, 0.035, "As+ N-LDD\nimplant")
    w.overlay.mask = MK[7]
    w.tag("n- LDD", "dop", "nminus", 3.6, inside=False)
    yield "B19"
    w.strip("pr")
    w.litho(MK[8], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B20"
    w.implant("pminus", 0.03, 0.035, "BF2+ P-LDD\nimplant")
    w.overlay.mask = MK[8]
    w.tag("p- LDD", "dop", "pminus", 16.6, inside=False)
    yield "B21"
    w.strip("pr")
    w.untag("Photoresist")
    w.deposit("usg", T["spacer"])
    w.etch(["usg", "oxide"], T["spacer"] + 0.05)
    w.tag("Sidewall spacer", "mat", "usg", GATE_N[0] - 0.07, inside=False)
    w.note("Conformal CVD oxide, then anisotropic etchback leaves spacers on gate sidewalls")
    yield "B22"
    w.litho(MK[7], T["pr"])
    w.implant("nplus", 0.06, 0.05, "As+ N S/D\nimplant")
    w.overlay.mask = MK[7]
    w.tag("Photoresist", "mat", "pr", 15.0)
    w.tag("n+ S/D", "dop", "nplus", 2.6)
    w.note("Mask 7 (N-LDD) reused; a new mask would make 19")
    yield "B23"
    w.strip("pr")
    w.litho(MK[9], T["pr"])
    w.implant("pplus", 0.06, 0.05, "B+ P S/D\nimplant")
    w.strip("pr")
    w.overlay.mask = MK[9]
    w.anneal({"nplus": 0.08, "pplus": 0.1, "nminus": 0.03, "pminus": 0.04})
    w.untag("Photoresist")
    w.tag("p+ S/D", "dop", "pplus", 17.4)
    w.note("Resist stripped, then RTP anneal activates all S/D implants")
    yield "B24"

    # ---------------- salicide ----------------
    w.silicide("tisi2", 0.03, 0.035)
    w.tag("TiSi2", "mat", "tisi2", 2.6, inside=False)
    w.note("Ar+ sputter clean, Ti dep, RTP 1 (C49), strip unreacted Ti, RTP 2 (C54)")
    yield "B25"

    # ---------------- contacts, W plugs ----------------
    w.deposit("nitride", T["pmd_nit"])
    w.deposit("bpsg", T["bpsg"], 0.9)
    w.reflow("bpsg", sigma=2.5)
    w.tag("Barrier nitride", "mat", "nitride", 3.6)
    w.tag("BPSG (PMD)", "mat", "bpsg", 3.6)
    yield "B26"
    w.litho(MK[10], T["pr"])
    w.tag("Photoresist", "mat", "pr", 4.0)
    yield "B27"
    w.etch(["bpsg", "nitride"], 1.6)
    w.overlay.mask = MK[10]
    w.note("Dry oxide etch stops on the nitride, then nitride etch stops on TiSi2")
    yield "B28"
    w.strip("pr")
    w.untag("Photoresist")
    zc = w_plug(w, "bpsg")
    w.tag("W plug", "mat", "w", 2.6)
    w.tag("Ti/TiN liner", "mat", "titin", 2.3 - 0.0, inside=False)
    w.note("Resist stripped; Ti/TiN glue + barrier, CVD W fills, CMP removes W and TiN on top")
    yield "B29"
    metal_stack(w, T["al"])
    w.tag("Al-Cu", "mat", "alcu", 5.0)
    w.tag("TiN ARC", "mat", "titin", 5.0, "top", inside=False)
    yield "B30"
    w.litho(MK[11], T["pr"])
    w.tag("Photoresist", "mat", "pr", 2.6)
    yield "B31"
    w.etch(["titin", "alcu"], 1.0)
    w.strip("pr")
    w.untag("Al-Cu", "Photoresist", "TiN ARC")
    w.tag("Metal 1", "mat", "alcu", 2.6)
    w.note("Cl2/BCl3 etch, resist stripped")
    yield "B32"
    m_top = w.top_of("alcu")

    # ---------------- interconnect levels 2..4 ----------------
    imd(w, m_top + T["arc"])
    w.tag("IMD1 (USG)", "mat", "usg", 5.5, m_top + 0.3)
    w.note("Dep / Ar sputter etch / dep fills gaps without voids; CMP planarizes")
    yield "B33"
    w.litho(MK[12], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B34"
    w.etch("usg", 1.2)
    w.strip("pr")
    w.untag("Photoresist")
    w.note("Via etch stops on TiN ARC / Al; resist stripped")
    yield "B35"
    w_plug(w, "usg")
    metal_stack(w, T["al"])
    w.tag("Via 1 (W)", "mat", "w", 10.0, m_top + 0.5)
    yield "B36"
    w.litho(MK[13], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B37"
    w.etch(["titin", "alcu"], 1.0)
    w.strip("pr")
    w.untag("Photoresist")
    m_top = w.top_of("alcu")
    w.tag("Metal 2", "mat", "alcu", 10.0, m_top - 0.2)
    yield "B38"
    imd(w, m_top + T["arc"])
    w.tag("IMD2", "mat", "usg", 5.5, m_top + 0.3)
    yield "B39"
    w.litho(MK[14], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B40"
    w.etch("usg", 1.2)
    w.strip("pr")
    w.untag("Photoresist")
    yield "B41"
    w_plug(w, "usg")
    metal_stack(w, T["al"])
    w.tag("Via 2 (W)", "mat", "w", 10.0, m_top + 0.5)
    yield "B42"
    w.litho(MK[15], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B43"
    w.etch(["titin", "alcu"], 1.0)
    w.strip("pr")
    w.untag("Photoresist")
    m_top = w.top_of("alcu")
    w.tag("Metal 3", "mat", "alcu", 10.0, m_top - 0.2)
    w.note("Etch, strip resist, then ~400 to 450 °C anneal")
    yield "B44"
    imd(w, m_top + T["arc"])
    w.tag("IMD3", "mat", "usg", 5.5, m_top + 0.3)
    yield "B45"
    w.litho(MK[16], T["pr"])
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "B46"
    w.etch("usg", 1.2)
    w.strip("pr")
    w.untag("Photoresist")
    yield "B47"
    w.deposit("titin", T["tin"], 0.8)
    w.deposit("alcu", T["al4"], 0.7)
    w.deposit("titin", T["arc"], 0.6)
    w.tag("Metal 4 (Al-Cu fills Via 3)", "mat", "alcu", 10.0, "top")
    w.note("No W plug: the top via is wide and shallow enough for Al to fill")
    yield "B48"
    w.litho(MK[17], T["pr"])
    w.tag("Photoresist", "mat", "pr", 10.0)
    yield "B49"
    w.etch(["titin", "alcu"], 1.6)
    w.strip("pr")
    w.untag("Photoresist", "Metal 4 (Al-Cu fills Via 3)")
    w.tag("Metal 4", "mat", "alcu", 10.0, "top")
    w.tag("Metal 4 (bond pad)", "mat", "alcu", 16.8, "top")
    yield "B50"
    w.deposit("usg", T["pusg"], 0.8)
    w.deposit("nitride", T["pnit"], 0.8)
    w.tag("Passivation nitride", "mat", "nitride", 6.0, "top")
    w.tag("Passivation USG", "mat", "usg", 6.0, "top")
    yield "B51"
    w.litho(MK[18], 1.0)
    w.tag("Photoresist", "mat", "pr", 10.0)
    yield "B52"
    w.etch(["nitride", "usg"], 1.6)
    w.strip("pr")
    w.untag("Photoresist", "Metal 4 (bond pad)")
    w.tag("Bond pad (open)", "mat", "alcu", 16.8, "top")
    yield "B53"
    w.note("Complete 4-metal CMOS cross-section")
    yield "B54"
