"""Flow C: state of the art in the 2000s (0.13 um and below, 200/300 mm).

SOI by SIMOX, STI down to the buried oxide, a-Si gate, LDD + oxide/nitride
spacers, CoSi2 salicide, W contacts and W local interconnect, five levels
of Cu / spin-on low-k (SOD) dual damascene with SiC seal and etch-stop
layers, nitride/PSG/nitride passivation, polyimide and a Pb-Sn C4 bump.

Layout (x in um): NMOS left, PMOS right as in Flow B; a scribe-lane region at
the far right holds the Mask 0 alignment mark. The W local interconnect
strap joins the NMOS and PMOS drains across the middle STI. Copper 5 on the
right is the bump pad. Sizes are schematic; the bump is drawn far smaller
than a real C4 bump (about 100 um).
"""
from shapely.geometry import box

from ..wafer import Mask, Wafer

FLOW = "Flow C: SOI, Co salicide, 5-level Cu/low-k, C4 bump (2000s)"
X0, X1 = 0.0, 22.0

ACT_N = (1.2, 8.6)
ACT_P = (11.4, 18.8)
SCRIBE_ACT = (20.2, 22.0)
MARK = (20.7, 21.4)
WELL_EDGE = 10.0
GATE_N = (4.6, 5.2)
GATE_P = (14.8, 15.4)
POLY_LI = (19.0, 19.6)
CONT = [(2.3, 2.9), (6.9, 13.1), (17.1, 17.7)]       # middle one is the W LI strap
VIA = [(2.35, 2.85), (9.75, 10.25), (17.15, 17.65)]
VIA_W = [(2.2, 3.0), (9.6, 10.4), (17.0, 17.8)]
CU = [(1.8, 3.4), (8.6, 11.4), (16.6, 18.2)]
CU_W = [(1.6, 3.6), (8.4, 11.6), (16.4, 18.4)]
CU5 = [(1.2, 4.0), (8.0, 12.0), (14.0, 19.6)]
PAD = (15.2, 18.4)
PI_OPEN = (15.6, 18.0)
BUMP = (14.8, 18.8)

T = dict(top_si=0.25, screen=0.03, mark=0.15, pad=0.03, nit=0.12, pr=0.5,
         liner=0.03, gox=0.03, asi=0.2, reox=0.02, ldd_ox=0.03, spn=0.12,
         co=0.03, cap_tin=0.02, cesl=0.05, psg=1.1, tin=0.03, w=1.0,
         sic=0.04, sod=0.35, teos=0.08, tan=0.03, seed=0.03,
         pnit1=0.06, ppsg=0.3, pnit2=0.4, pi=0.8, ubm=0.08, pbsn=1.4)


def dark(number, name, holes):
    h = sorted(holes)
    chrome = [(X0, h[0][0])] + [(a[1], b[0]) for a, b in zip(h, h[1:])] + [(h[-1][1], X1)]
    return Mask(number, name, [c for c in chrome if c[1] > c[0]], "dark field")


NMOS_SIDE = [(WELL_EDGE, X1)]                  # chrome covers PMOS side + scribe
PMOS_SIDE = [(X0, WELL_EDGE), (20.0, X1)]      # chrome covers NMOS side + scribe
MK = {
    0: dark("0", "alignment marks", [MARK]),
    1: Mask("1", "STI (active area)", [ACT_N, ACT_P, SCRIBE_ACT], "clear field"),
    2: Mask("2", "N-well", PMOS_SIDE, "dark field"),
    3: Mask("3", "P-well", NMOS_SIDE, "dark field"),
    4: Mask("4", "gate and local interconnect", [GATE_N, GATE_P, POLY_LI], "clear field"),
    5: Mask("5", "NMOS LDD", NMOS_SIDE, "dark field"),
    6: Mask("6", "PMOS LDD", PMOS_SIDE, "dark field"),
    7: Mask("7", "NMOS S/D", NMOS_SIDE, "dark field"),
    8: Mask("8", "PMOS S/D", PMOS_SIDE, "dark field"),
    9: dark("9", "contact and local interconnect", CONT),
    10: dark("10", "Via 1", VIA),
    11: dark("11", "Metal trench 1", CU),
    12: dark("12", "Metal trench 2", CU),
    13: dark("13", "Via 2", VIA),
    14: dark("14", "Via 3", VIA),
    15: dark("15", "Metal trench 3", CU),
    16: dark("16*", "Via 4", VIA_W),
    17: dark("17*", "Metal trench 4", CU_W),
    18: dark("18*", "Via 5", VIA_W),
    19: dark("19*", "Metal trench 5", CU5),
    20: dark("20*", "bonding pad (passivation)", [PAD]),
    21: dark("21*", "polyimide opening", [PI_OPEN]),
    22: Mask("22*", "solder bump", [BUMP], "clear field"),
}

LOWK = ("teos", "sod", "sic")


def make_wafer():
    w = Wafer(X0, X1, zbot=-1.6)
    w.mats["si"] = box(X0, -1.6, X1, -T["top_si"])
    return w


def stack(w, seal=True):
    """SiC seal, SOD, SiC etch stop, SOD, PE-TEOS cap (one damascene level)."""
    if seal:
        w.deposit("sic", T["sic"], 0.9)
    w.spin_coat("sod", T["sod"], planarity=0.95)
    w.deposit("sic", T["sic"], 0.9)
    w.spin_coat("sod", T["sod"], planarity=0.95)
    w.deposit("teos", T["teos"], 0.9)


def metallize(w):
    w.deposit("tatan", T["tan"], 0.7)
    w.deposit("cu", T["seed"], 0.6)
    w.fill_planar("cu", w.top_of("cu") + 0.25)


def cu_cmp(w):
    w.cmp(w.top_of("teos") - 0.02)


def build(w: Wafer):
    gn, gp = sum(GATE_N) / 2, sum(GATE_P) / 2
    PR = T["pr"]

    # ---------------- SOI by SIMOX ----------------
    w.tag("p-type Si wafer", "mat", "si", 5.0, "bottom")
    w.note("Bare p-type (100) wafer")
    yield "C1"
    w.implant("oxy", 0.35, 0.15, "O+ high dose\n(~1e17 to 2e18 cm-2)\nwafer hot")
    w.tag("Implanted oxygen", "dop", "oxy", 5.0)
    w.note("Oxygen ions land below the surface; the top Si stays crystalline")
    yield "C2"
    w.dop_to_mat("oxy", "box")
    w.untag("Implanted oxygen")
    w.tag("Buried oxide (BOX)", "mat", "box", 5.0)
    w.tag("Top Si layer", "mat", "si", 5.0, "top")
    w.note("~1300 °C anneal: O precipitates into a continuous SiO2 layer, damage anneals")
    yield "C3"
    w.note("Clean before epitaxy")
    yield "C4"
    w.deposit("si", T["top_si"])
    w.untag("Top Si layer")
    w.tag("Device Si (SIMOX top Si + epi)", "mat", "si", 5.0, "top")
    yield "C5"
    yield "C6"

    # ---------------- alignment marks ----------------
    w.oxidize(T["screen"])
    w.tag("Screen oxide", "mat", "oxide", 5.0)
    yield "C7"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "C8"
    w.show_mask(MK[0])
    w.note("Mask 0 prints the marks that every later mask aligns to")
    yield "C9"
    w.expose(MK[0])
    w.tag("Exposed resist", "mat", "pr_x", sum(MARK) / 2, inside=False)
    yield "C10"
    w.develop()
    w.untag("Exposed resist")
    yield "C11"
    w.etch("oxide", 0.05)
    w.etch("si", T["mark"])
    w.tag("Alignment mark (in scribe lane)", "mat", "si", sum(MARK) / 2, "top", inside=False)
    yield "C12"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C13"
    w.etch("oxide", T["screen"] + 0.01, "iso")
    w.untag("Screen oxide")
    yield "C14"
    yield "C15"

    # ---------------- STI to BOX ----------------
    w.oxidize(T["pad"])
    w.tag("Pad oxide", "mat", "oxide", 5.0)
    yield "C16"
    w.deposit("nitride", T["nit"])
    w.tag("Nitride", "mat", "nitride", 5.0)
    yield "C17"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "C18"
    w.show_mask(MK[1])
    yield "C19"
    w.expose(MK[1])
    yield "C20"
    w.develop()
    yield "C21"
    w.etch("nitride", 0.2)
    w.etch("oxide", 0.05)
    yield "C22"
    w.strip("pr")
    w.untag("Photoresist")
    w.note("Patterned nitride is now the hard mask for the Si etch")
    yield "C23"
    w.etch("si", 1.0)
    w.note("Si etched through the thin device layer, stopping on the BOX")
    yield "C24"
    yield "C25"
    w.oxidize_conformal(T["liner"])
    w.tag("Liner oxide", "mat", "oxide", 10.0, -0.15, inside=False)
    yield "C26"
    w.deposit("usg", 0.6, conformality=0.35)
    w.tag("HDP USG", "mat", "usg", 10.0)
    yield "C27"
    w.cmp(w.top_of("nitride"))
    w.untag("Liner oxide")
    yield "C28"
    w.strip("nitride")
    w.untag("Nitride")
    yield "C29a"
    w.etch(["oxide", "usg"], T["pad"] + 0.02, "iso")
    w.untag("Pad oxide", "HDP USG")
    w.tag("STI oxide", "mat", "usg", 10.0)
    yield "C29b"
    yield "C30"
    w.oxidize(0.03, blockers=("usg", "nitride"))
    w.tag("Sacrificial oxide", "mat", "oxide", 5.0)
    yield "C31"

    # ---------------- wells and VT ----------------
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "C32"
    w.show_mask(MK[2])
    yield "C33"
    w.expose(MK[2])
    yield "C34"
    w.develop()
    yield "C35"
    w.implant("nwell", 0.17, 0.1, "P+ (phosphorus ions)\nN-well implant")
    w.tag("N-well", "dop", "nwell", 13.0, "bottom")
    yield "C36"
    w.implant("vtp", 0.03, 0.025, "B+ (boron ions)\nPMOS VT adjust")
    w.tag("PMOS VT adjust", "dop", "vtp", 16.6, inside=False)
    yield "C37"
    w.strip("pr")
    yield "C38"
    w.spin_coat("pr", PR)
    yield "C39"
    w.show_mask(MK[3])
    yield "C40"
    w.expose(MK[3])
    yield "C41"
    w.develop()
    yield "C42"
    w.implant("pwell", 0.17, 0.1, "B+ (boron ions)\nP-well implant")
    w.tag("P-well", "dop", "pwell", 7.0, "bottom")
    yield "C43"
    w.implant("vtn", 0.03, 0.025, "P+ (phosphorus ions)\nNMOS VT adjust\n(as on slide)")
    w.tag("NMOS VT adjust", "dop", "vtn", 3.6, inside=False)
    yield "C44"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C45"
    w.etch(["oxide", "usg"], 0.04, "iso")
    w.untag("Sacrificial oxide")
    yield "C46"
    yield "C47"

    # ---------------- gate ----------------
    w.oxidize(T["gox"], blockers=("usg", "nitride"))
    w.tag("Gate oxide", "mat", "oxide", 3.6)
    yield "C48"
    w.deposit("asi", T["asi"])
    w.tag("Amorphous Si", "mat", "asi", 3.6)
    yield "C49"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 3.6)
    yield "C50_51"
    w.show_mask(MK[4])
    yield "C53"
    w.expose(MK[4])
    yield "C54"
    w.develop()
    yield "C55"
    w.etch("asi", 0.35)
    w.untag("Amorphous Si")
    w.tag("a-Si gate (NMOS)", "mat", "asi", gn)
    w.tag("a-Si gate (PMOS)", "mat", "asi", gp)
    w.tag("a-Si local interconnect", "mat", "asi", sum(POLY_LI) / 2)
    yield "C56"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C57"
    yield "C58"
    w.mats["poly"] = w.mats.pop("asi")
    for t in w.tags:
        if t.key == "asi":
            t.key = "poly"
            t.text = t.text.replace("a-Si", "Poly")
    w.oxidize_conformal(T["reox"], targets=("poly",))
    w.tag("Poly re-oxidation", "mat", "oxide", GATE_N[0] - 0.01, inside=False)
    w.note("Anneal crystallizes a-Si into fine-grain poly; thin oxide seals the gate")
    yield "C59"

    # ---------------- LDD, spacers, S/D ----------------
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 15.0)
    yield "C60"
    w.show_mask(MK[5])
    yield "C61"
    w.expose(MK[5])
    yield "C62"
    w.develop()
    yield "C63"
    w.implant("nminus", 0.025, 0.025, "Sb+ (antimony)\nNMOS LDD")
    w.tag("n- LDD", "dop", "nminus", 3.6, inside=False)
    yield "C64"
    w.strip("pr")
    yield "C65"
    w.spin_coat("pr", PR)
    yield "C66"
    w.show_mask(MK[6])
    yield "C67"
    w.expose(MK[6])
    yield "C68"
    w.develop()
    yield "C69"
    w.implant("pminus", 0.025, 0.025, "BF2+\nPMOS LDD")
    w.tag("p- LDD", "dop", "pminus", 16.6, inside=False)
    yield "C70"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C71"
    w.deposit("usg", T["ldd_ox"])
    w.deposit("nitride", T["spn"])
    w.tag("Spacer nitride", "mat", "nitride", 3.6)
    yield "C72"
    w.etch(["nitride", "usg", "oxide"], T["ldd_ox"] + T["spn"] + 0.05)
    w.untag("Spacer nitride", "Gate oxide")
    w.tag("Nitride spacer", "mat", "nitride", GATE_N[0] - 0.06, inside=False)
    yield "C73"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 15.0)
    yield "C74"
    w.show_mask(MK[7])
    yield "C75"
    w.expose(MK[7])
    yield "C76"
    w.develop()
    yield "C77"
    w.implant("nplus", 0.06, 0.05, "As+\nNMOS S/D")
    w.tag("n+ S/D", "dop", "nplus", 2.6)
    yield "C78"
    w.strip("pr")
    yield "C79"
    w.spin_coat("pr", PR)
    yield "C80"
    w.show_mask(MK[8])
    yield "C81"
    w.expose(MK[8])
    yield "C82"
    w.develop()
    yield "C83"
    w.implant("pplus", 0.06, 0.05, "B+\nPMOS S/D")
    w.tag("p+ S/D", "dop", "pplus", 17.4)
    yield "C84"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C85"
    w.anneal({"nplus": 0.05, "pplus": 0.06, "nminus": 0.02, "pminus": 0.02, "nwell": 0.05, "pwell": 0.05})
    w.note("Spike / RTA anneal: seconds at ~1000 to 1100 °C")
    yield "C86"

    # ---------------- CoSi2 ----------------
    w.overlay.sputter = "Ar+ sputter etch"
    w.etch("oxide", 0.025)
    w.note("Removes native oxide so Co touches clean Si")
    yield "C87"
    w.deposit("co", T["co"], 0.8)
    w.deposit("titin", T["cap_tin"], 0.8)
    w.tag("Co", "mat", "co", 6.0, inside=False)
    w.tag("TiN cap", "mat", "titin", 6.0, inside=False)
    yield "C88"
    w.react("co", "cosi2", 0.03, 0.03)
    w.tag("CoSi2", "mat", "cosi2", 2.6, inside=False)
    w.note("Co reacts only where it touches Si (S/D, gates)")
    yield "C89"
    w.strip("co", "titin")
    w.untag("Co", "TiN cap")
    yield "C90"

    # ---------------- PMD, W contacts and local interconnect ----------------
    w.deposit("nitride", T["cesl"], 0.8)
    w.tag("Contact etch-stop nitride", "mat", "nitride", 6.0, inside=False)
    yield "C91"
    w.deposit("psg", T["psg"], 0.4)
    w.tag("PSG", "mat", "psg", 6.0)
    yield "C92"
    w.cmp(0.85)
    yield "C93"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 5.0)
    yield "C94"
    w.show_mask(MK[9])
    yield "C95"
    w.expose(MK[9])
    yield "C96"
    w.develop()
    yield "C97"
    w.etch(["psg", "nitride"], 1.2)
    w.note("Oxide etch stops on nitride; nitride then opened to CoSi2 / STI")
    yield "C98"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C99"
    w.overlay.sputter = "Ar+ sputter etch"
    yield "C100"
    w.deposit("titin", T["tin"], 0.8)
    w.tag("Ti/TiN", "mat", "titin", 2.6, inside=False)
    yield "C110"
    w.deposit("w", T["w"], 1.0)
    yield "C111"
    w.cmp(w.top_of("psg", "max"))
    w.tag("W contact", "mat", "w", 2.6)
    w.tag("W local interconnect", "mat", "w", 10.0)
    yield "C112"

    # ---------------- Cu level 1 (via first, partial via) ----------------
    w.deposit("sic", T["sic"], 0.9)
    w.tag("SiC seal", "mat", "sic", 6.0, inside=False)
    yield "C113"
    w.spin_coat("sod", T["sod"], planarity=0.95)
    w.tag("SOD low-k", "mat", "sod", 6.0)
    yield "C114"
    w.note("Hot plate / furnace cure crosslinks the spin-on film (no shape change)")
    yield "C115"
    w.deposit("sic", T["sic"], 0.9)
    w.tag("SiC etch stop", "mat", "sic", 6.0, inside=False)
    yield "C116"
    w.spin_coat("sod", T["sod"], planarity=0.95)
    yield "C117"
    w.deposit("teos", T["teos"], 0.9)
    w.tag("PE-TEOS cap", "mat", "teos", 6.0)
    yield "C118"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C119"
    w.show_mask(MK[10])
    yield "C120"
    w.expose(MK[10])
    yield "C121"
    w.develop()
    w.etch(list(LOWK), T["teos"] + T["sod"] + T["sic"] + 0.2)
    w.note("Develop, then (implied) partial via etch through cap, SOD and etch stop")
    yield "C122"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C123"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C124"
    w.show_mask(MK[11])
    yield "C125"
    w.expose(MK[11])
    yield "C126"
    w.develop()
    yield "C127"
    w.etch(["teos", "sod"], T["teos"] + T["sod"])
    w.etch("sic", T["sic"] + 0.01)
    w.note("Trench etch stops on SiC; via completed; SiC seal opened to W")
    yield "C128"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C129"
    w.overlay.sputter = "Ar+ sputter clean"
    yield "C130"
    w.deposit("tatan", T["tan"], 0.7)
    w.tag("Ta/TaN barrier", "mat", "tatan", 2.6, inside=False)
    yield "C131"
    w.deposit("cu", T["seed"], 0.6)
    w.tag("Cu seed", "mat", "cu", 6.0, inside=False)
    yield "C132"
    w.fill_planar("cu", w.top_of("cu") + 0.25)
    w.untag("Cu seed")
    w.tag("Electroplated Cu", "mat", "cu", 6.0)
    yield "C133"
    w.note("~100 to 400 °C anneal: grain growth, lower resistivity")
    yield "C134"
    cu_cmp(w)
    w.untag("Electroplated Cu")
    w.tag("Copper 1", "mat", "cu", 2.6, "top")
    yield "C135"

    # ---------------- Cu level 2 (trench first) ----------------
    w.deposit("sic", T["sic"], 0.9)
    yield "C136"
    w.spin_coat("sod", T["sod"], planarity=0.95)
    yield "C137"
    yield "C138"
    w.deposit("sic", T["sic"], 0.9)
    yield "C139"
    w.spin_coat("sod", T["sod"], planarity=0.95)
    yield "C140"
    w.deposit("teos", T["teos"], 0.9)
    yield "C141"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C142"
    w.show_mask(MK[12])
    yield "C143"
    w.expose(MK[12])
    yield "C144"
    w.develop()
    yield "C145"
    w.etch(["teos", "sod"], T["teos"] + T["sod"])
    yield "C146"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C147"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C148"
    w.show_mask(MK[13])
    yield "C149"
    w.expose(MK[13])
    yield "C150"
    w.develop()
    yield "C151"
    w.etch(["sic", "sod"], T["sic"] + T["sod"] + T["sic"] + 0.01)
    yield "C152"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C153"
    w.overlay.sputter = "H2 plasma (reducing)"
    w.note("Reduces CuO on the via bottom without sputtering Cu onto low-k walls")
    yield "C154"
    w.deposit("tatan", T["tan"], 0.7)
    yield "C155a"
    w.deposit("cu", T["seed"], 0.6)
    yield "C155b"
    w.fill_planar("cu", w.top_of("cu") + 0.25)
    yield "C156a"
    yield "C156b"
    cu_cmp(w)
    w.tag("Copper 2", "mat", "cu", 10.0, "top")
    yield "C157"

    # ---------------- Cu level 3 (embedded via hard mask) ----------------
    w.deposit("sic", T["sic"], 0.9)
    w.spin_coat("sod", T["sod"], planarity=0.95)
    yield "C158"
    w.deposit("sic", T["sic"], 0.9)
    yield "C159"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C160"
    w.show_mask(MK[14])
    yield "C161"
    w.expose(MK[14])
    yield "C162"
    w.develop()
    yield "C163a"
    w.etch("sic", T["sic"] + 0.005)
    w.note("Only the SiC is etched: via pattern stored in the embedded hard mask")
    yield "C164a"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C163b"
    w.spin_coat("sod", T["sod"], planarity=0.95)
    w.deposit("teos", T["teos"], 0.9)
    yield "C164b"
    w.spin_coat("pr", PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C165"
    w.show_mask(MK[15])
    yield "C166"
    w.expose(MK[15])
    yield "C167"
    w.develop()
    yield "C168"
    w.etch(["teos", "sod"], T["teos"] + 2 * T["sod"] + T["sic"] + 0.05)
    w.etch("sic", T["sic"] + 0.01)
    w.note("One etch: trench stops on SiC hard mask, via continues where SiC is open")
    yield "C169"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C170"
    w.overlay.sputter = "H2 plasma (reducing)"
    yield "C171"
    metallize(w)
    cu_cmp(w)
    w.tag("Copper 3", "mat", "cu", 10.0, "top")
    w.note("Ta/TaN, Cu seed, ECP, anneal, CMP (implied on the slides)")
    yield "C171a"

    # ---------------- Cu level 4 ----------------
    stack(w)
    yield "C172"
    w.litho(MK[16], PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C173"
    w.etch(["teos", "sod", "sic"], T["teos"] + 2 * T["sod"] + T["sic"])
    w.overlay.mask = MK[16]
    yield "C174"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C175"
    w.litho(MK[17], PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C176"
    w.etch(["teos", "sod"], T["teos"] + T["sod"])
    w.etch("sic", T["sic"] + 0.01)
    w.overlay.mask = MK[17]
    yield "C177"
    w.strip("pr")
    w.untag("Photoresist")
    w.overlay.sputter = "H2 plasma (reducing)"
    yield "C178a"
    metallize(w)
    cu_cmp(w)
    w.tag("Copper 4", "mat", "cu", 10.0, "top")
    yield "C179a"

    # ---------------- Cu level 5 ----------------
    stack(w)
    yield "C178b"
    w.litho(MK[18], PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C179b"
    w.etch(["teos", "sod", "sic"], T["teos"] + 2 * T["sod"] + T["sic"])
    w.overlay.mask = MK[18]
    yield "C180"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C181"
    w.litho(MK[19], PR)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C182"
    w.etch(["teos", "sod"], T["teos"] + T["sod"])
    w.etch("sic", T["sic"] + 0.01)
    w.overlay.mask = MK[19]
    yield "C183"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C184"
    w.overlay.sputter = "H2 plasma (reducing)"
    yield "C185"
    metallize(w)
    cu_cmp(w)
    w.tag("Copper 5", "mat", "cu", 10.0, "top")
    w.tag("Copper 5 (bump pad)", "mat", "cu", 16.8, "top")
    yield "C186"

    # ---------------- passivation, polyimide, bump ----------------
    w.deposit("nitride", T["pnit1"], 0.9)
    w.deposit("psg", T["ppsg"], 0.9)
    w.deposit("nitride", T["pnit2"], 0.9)
    w.tag("Passivation (nitride / PSG / nitride)", "mat", "nitride", 6.0, "top")
    yield "C187"
    w.litho(MK[20], 0.8)
    w.tag("Photoresist", "mat", "pr", 6.0)
    yield "C188"
    w.etch(["nitride", "psg"], 1.0)
    w.overlay.mask = MK[20]
    yield "C189"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C190"
    w.spin_coat("polyimide", T["pi"], planarity=0.8)
    w.tag("Polyimide", "mat", "polyimide", 6.0)
    yield "C191"
    w.remove_in("polyimide", [PI_OPEN])
    w.overlay.mask = MK[21]
    w.note("Photosensitive polyimide: exposed and developed, then cured ~350 °C")
    yield "C192"
    w.overlay.sputter = "Ar+ sputter etch"
    yield "C193"
    w.deposit("ubm", T["ubm"], 0.8)
    w.tag("UBM (Cr/Cu/Au)", "mat", "ubm", 16.8, "top", inside=False)
    yield "C194"
    w.deposit("pbsn", T["pbsn"], 0.8)
    w.tag("Pb-Sn", "mat", "pbsn", 16.8, "top")
    yield "C195"
    w.litho(MK[22], 0.8)
    w.tag("Photoresist", "mat", "pr", 16.8)
    yield "C196"
    w.etch(["pbsn", "ubm"], 3.0)
    yield "C197"
    w.strip("pr")
    w.untag("Photoresist")
    yield "C198"
    w.reflow_ball("pbsn", "ubm")
    w.untag("Pb-Sn")
    w.tag("Pb-Sn solder bump (C4)", "mat", "pbsn", 16.8, "top")
    w.note("Heated above the solder melting point: surface tension pulls it into a ball")
    yield "C199"
    w.note("Complete cross-section: SOI CMOS, CoSi2, W LI, 5-level Cu/low-k, C4 bump")
    yield "C200"
