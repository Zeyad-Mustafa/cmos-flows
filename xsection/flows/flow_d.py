"""Flow D: a 2020s gate-all-around (GAA) nanosheet CMOS flow with backside
power delivery and a direct backside contact (N2 / A16 class, schematic).

The page is an X-cut: a vertical cut along one fin, across the gates. NMOS
(left) and PMOS (right) are drawn side by side in one cut, as in Flows A to C;
in a real cell they sit on different fins. Everything that happens in the
direction normal to the page (fin patterning by SAQP, gate cut, the lateral
SiGe etch that reaches the sheets from the fin sides) is explained in the
text and drawn by its result.

Units: 1 drawing unit = 10 nm, no vertical exaggeration. Films thinner than
about 2 nm are drawn thicker. Each device has two active gates sharing one
drain; the outer S/D regions are the sources, which get backside contacts
to the power rails. The fin ends sit under edge dummy gates.
"""
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from ..wafer import EMPTY, Mask, Wafer, clean

FLOW = "Flow D: GAA nanosheet, backside power (2020s, N2/A16 class, schematic)"
VE = 1.0
MARGIN = 8.0
LEGEND_NCOL = 5
BOTTOM_IN = 1.3
SCALE = (5.0, "50 nm", "1 drawing unit = 10 nm; no vertical exaggeration; films thinner "
         "than ~2 nm drawn thicker; schematic, not a simulation")
NAMES = {
    "si": "Si (substrate, Si cap, channel sheets)",
    "usg": "STI oxide (flowable CVD)",
    "oxide": "SiO2 (pad oxide, STI liner)",
    "nitride": "SiN (hard mask, passivation)",
    "asi": "Amorphous Si (dummy gate)",
    "titin": "Ti/TiN liner",
    "tisi2": "TiSi (contact silicide)",
    "w": "Tungsten (W)",
    "sic": "SiCN / SiC (etch stop, cap)",
}

X0, X1 = -1.4, 37.0
FIN_N = (1.0, 15.4)
FIN_P = (20.2, 34.6)
GATES = [1.0, 5.8, 10.6, 15.4, 20.2, 25.0, 29.8, 34.6]
LG, SP = 1.6, 0.6
MID = 17.8                      # boundary between NMOS and PMOS halves

SRC_N = [(2.4, 4.4), (12.0, 14.0)]
DRN_N = [(7.2, 9.2)]
SRC_P = [(21.6, 23.6), (31.2, 33.2)]
DRN_P = [(26.4, 28.4)]
PLH = [(2.9, 3.9), (12.5, 13.5), (22.1, 23.1), (31.7, 32.7)]
MD = [(6.8, 9.6), (26.0, 28.8)]
VG = [(5.3, 6.3)]
VD = [(7.9, 8.9), (26.9, 27.9)]
M0 = [(2.0, 6.5), (7.7, 28.8)]
M1 = [(2.2 + 2.8 * k - 0.7, 2.2 + 2.8 * k + 0.7) for k in range(13)]
V0 = [(4.5, 5.5), (15.7, 16.7)]
M2 = [(1.0, 9.0), (13.5, 30.5)]
V1 = [(4.6, 5.4), (15.8, 16.6)]
M3 = [(1.5, 4.3), (7.1, 9.9), (12.7, 15.5), (18.3, 21.1), (23.9, 26.7), (29.5, 32.3)]
V2 = [(3.2, 4.0), (14.2, 15.0)]
BM0 = [(1.6, 14.8), (20.8, 34.0)]
BM1 = [(2.6, 13.8), (21.8, 33.0)]
PAD = (24.0, 31.0)
BUMP = (23.4, 31.6)

# heights (drawing units, 10 nm)
Z_ESL, Z_CAP, Z_BDI = 1.0, 3.0, 4.0
SL = [("sige", 0.9), ("si", 0.55)] * 3
Z_TOP = Z_BDI + sum(t for _, t in SL)          # 8.35
Z_STI = -3.0
Z_GATE = 14.5
Z_EPI = Z_TOP + 0.5


def dark(number, name, holes):
    h = sorted(holes)
    chrome = [(X0, h[0][0])] + [(a[1], b[0]) for a, b in zip(h, h[1:])] + [(h[-1][1], X1)]
    return Mask(number, name, [c for c in chrome if c[1] > c[0]], "dark field")


MK = {
    1: Mask("1", "fin / active", [FIN_N, FIN_P], "clear field"),
    2: Mask("2", "dummy gate (EUV)", [(g - LG / 2, g + LG / 2) for g in GATES], "clear field"),
    3: dark("3", "backside contact placeholder", PLH),
    4: dark("4", "NMOS S/D epi open", [(X0, MID)]),
    5: dark("5", "PMOS S/D epi open", [(MID, X1)]),
    6: dark("6", "NMOS gate open (remove p-WFM)", [(X0, MID)]),
    7: dark("7", "drain contact MD (self-aligned)", MD),
    8: dark("8", "gate contact VG (over active)", VG),
    9: dark("9", "drain via VD", VD),
    10: dark("10", "M0 (EUV)", M0),
    11: dark("11", "M1 trench (EUV)", M1),
    12: dark("12", "V0 via (EUV)", V0),
    13: dark("13", "backside power rail BM0", BM0),
    14: dark("14", "bump (Cu pillar)", [BUMP]),
}

PR = 3.0


def make_wafer():
    return Wafer(X0, X1, zbot=-8.0, dx=0.02)


def carve(w, keys, intervals, zlo, zhi):
    cut = unary_union([box(a, zlo, b, zhi) for a, b in intervals])
    for k in keys:
        if k in w.mats:
            w.set(k, w.mats[k].difference(cut))
    return cut


def epi(w, key, cavities, z0=Z_BDI - 0.05, zt=Z_EPI, facet=0.35):
    shapes = [Polygon([(a, z0), (b, z0), (b, zt - facet), (b - facet, zt),
                       (a + facet, zt), (a, zt - facet)]) for a, b in cavities]
    w.add(key, unary_union(shapes).intersection(w.air()))


def coat_expose(w, n):
    w.spin_coat("pr", PR, planarity=0.9)
    w.expose(MK[n])


def build(w: Wafer):
    """Yield step IDs; keep the geometry light (iterative isotropic etches
    leave staircase boundaries with very many vertices)."""
    import shapely
    for sid in _build(w):
        for k, g in list(w.mats.items()):
            if shapely.get_num_coordinates(g) > 1200:
                w.set(k, g.simplify(0.008, preserve_topology=True))
        yield sid


def _build(w: Wafer):
    xn, xp = 8.2, 27.4                # label positions (drains)

    # ================= substrate and epitaxy =================
    w.tag("p-type Si wafer (300 mm)", "mat", "si", 18.0, "bottom")
    w.note("Bare p-type (100) wafer, 300 mm")
    yield "D1"
    w.note("SC-1 / SC-2, HF last, then an in-situ H2 bake removes the native oxide")
    yield "D2"
    w.deposit("esl", Z_ESL, 0.0)
    w.deposit("si", Z_CAP - Z_ESL, 0.0)
    w.tag("SiGe etch-stop layer", "mat", "esl", 18.0)
    w.tag("Si cap", "mat", "si", 18.0, "top")
    w.note("Etch-stop for backside thinning later; Si cap on top keeps the surface Si")
    yield "D3"
    w.deposit("sige_hi", Z_BDI - Z_CAP, 0.0)
    w.tag("High-Ge SiGe (future BDI)", "mat", "sige_hi", 18.0)
    w.note("~55 to 60% Ge: can be removed selectively to the ~25 to 30% Ge layers above")
    yield "D4"
    for k, t in SL:
        w.deposit(k, t, 0.0)
    w.tag("Si channel sheet 3", "mat", "si", 18.0, "top")
    w.tag("SiGe (sacrificial)", "mat", "sige", 18.0, Z_TOP - 0.55 - 0.45)
    w.note("Three Si sheets (~5 to 6 nm) between SiGe layers (~9 nm); thickness set by epitaxy")
    yield "D5"

    # ================= fin and STI =================
    w.deposit("oxide", 0.2, 0.0)
    w.deposit("nitride", 2.0, 0.0)
    w.tag("SiN hard mask", "mat", "nitride", 18.0)
    yield "D6"
    coat_expose(w, 1)
    w.tag("Photoresist", "mat", "pr", 8.0)
    w.tag("Exposed resist", "mat", "pr_x", 17.8, inside=False)
    w.note("The SAQP fin lines lie normal to the page")
    yield "D7"
    w.develop()
    w.untag("Exposed resist")
    yield "D8"
    w.etch(["nitride", "oxide", "si", "sige", "sige_hi", "esl"], Z_TOP + 2.2 - Z_STI)
    w.note("Anisotropic plasma etch through the hard mask, the stack and into the substrate")
    w.untag("Si channel sheet 3", "SiGe (sacrificial)", "High-Ge SiGe (future BDI)", "Si cap",
            "SiGe etch-stop layer", "SiN hard mask")
    w.tag("SiN hard mask", "mat", "nitride", 25.0)
    w.tag("Si channel sheet", "mat", "si", 25.0, Z_TOP - 0.25, inside=False)
    w.tag("SiGe (sacrificial)", "mat", "sige", 25.0, Z_TOP - 0.55 - 0.45, inside=False)
    w.tag("High-Ge SiGe (future BDI)", "mat", "sige_hi", 25.0, Z_BDI - 0.5, inside=False)
    w.tag("Si cap", "mat", "si", 27.4, Z_CAP - 1.0, inside=False)
    w.tag("SiGe etch-stop layer", "mat", "esl", 27.4, Z_ESL - 0.5, inside=False)
    yield "D9"
    w.strip("pr")
    w.untag("Photoresist")
    yield "D10"
    w.deposit("oxide", 0.2)
    w.tag("STI liner", "mat", "oxide", 17.8, "bottom", inside=False)
    yield "D11"
    w.fill_planar("usg", Z_TOP + 4.0)
    w.tag("STI oxide", "mat", "usg", 17.8)
    w.note("Flowable CVD oxide fills the narrow trenches, then a steam anneal densifies it")
    yield "D12"
    w.cmp(Z_TOP + 2.2)
    yield "D13"
    w.etch(["usg", "oxide"], Z_TOP + 2.2 - Z_CAP)
    w.note("Oxide recess exposes the stack (fin reveal); STI top ends near the high-Ge layer")
    yield "D14"
    w.strip("nitride")
    w.etch("oxide", 0.25)
    w.untag("SiN hard mask")
    yield "D15"

    # ================= dummy gate =================
    w.deposit("dox", 0.2)
    w.tag("Dummy gate oxide", "mat", "dox", 18.0, inside=False)
    yield "D16"
    w.fill_planar("asi", Z_GATE + 1.0)
    w.cmp(Z_GATE)
    w.tag("Amorphous Si (dummy gate)", "mat", "asi", 18.0)
    yield "D17"
    w.deposit("ghm", 2.0, 0.0)
    w.tag("Gate hard mask", "mat", "ghm", 18.0)
    yield "D18"
    coat_expose(w, 2)
    w.tag("Photoresist", "mat", "pr", 5.8)
    yield "D19"
    w.develop()
    yield "D20"
    w.etch("ghm", 2.2)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D21"
    w.etch("asi", 20.0)
    w.untag("Amorphous Si (dummy gate)")
    w.tag("Dummy gate (a-Si)", "mat", "asi", 5.8)
    w.tag("Edge dummy gate (fin end)", "mat", "asi", 15.4, inside=False)
    w.note("Etch stops on the thin dummy oxide; gates on a ~45 to 50 nm pitch")
    yield "D22"

    # ================= BDI, spacers, S/D cavities =================
    g = w.mats.pop("sige_hi")
    w.add_void(g)
    w.untag("High-Ge SiGe (future BDI)")
    w.note("Lateral etch from the fin sides (normal to the page); the gates hold the stack")
    yield "D23"
    w.deposit("spacer", 0.6)
    w.voids = EMPTY
    w.tag("Gate spacer (low-k)", "mat", "spacer", 4.7, inside=False)
    w.tag("Bottom dielectric isolation (BDI)", "mat", "spacer", 18.0, Z_BDI - 0.5, inside=False)
    w.note("One ALD film forms the gate spacer and fills the gap as the BDI layer")
    yield "D24"
    w.etch(["spacer", "dox"], 0.85)
    w.untag("Dummy gate oxide")
    yield "D25"
    w.etch(["si", "sige"], 6.0)
    w.untag("Si channel sheet", "SiGe (sacrificial)")
    w.tag("Si channel sheet", "mat", "si", 5.8, Z_TOP - 0.25)
    w.tag("SiGe (sacrificial)", "mat", "sige", 5.8, Z_TOP - 0.55 - 0.45)
    w.note("Stack etched between the spacers down to the BDI")
    yield "D26"
    w.etch("sige", 0.6, "iso", dz=0.1)
    w.note("SiGe recessed ~6 nm from each cavity wall; Si sheets barely etched")
    yield "D27"
    w.deposit("inner", 0.5)
    yield "D28"
    w.etch("inner", 0.62, "iso", dz=0.1)
    w.tag("Inner spacer", "mat", "inner", 7.2 + 0.05 - 0.3, Z_TOP - 0.55 - 0.45, inside=False)
    yield "D29"

    # ================= backside contact placeholder =================
    coat_expose(w, 3)
    w.tag("Photoresist", "mat", "pr", 8.2)
    yield "D30"
    w.develop()
    yield "D31"
    w.etch(["spacer", "si"], Z_BDI - Z_ESL)
    w.note("Trench under each source, through the BDI and the Si cap, stops on the SiGe etch-stop")
    yield "D32"
    w.strip("pr")
    w.untag("Photoresist")
    yield "D33"
    w.add("plh", unary_union([box(a, Z_ESL - 0.1, b, Z_BDI) for a, b in PLH]).intersection(w.air()))
    w.tag("SiGe placeholder", "mat", "plh", 3.4, inside=False)
    w.note("Bottom-up SiGe epitaxy; later replaced by the backside contact")
    yield "D34"

    # ================= source/drain epitaxy =================
    w.deposit("eliner", 0.2)
    w.tag("Epi-block liner", "mat", "eliner", 25.0, Z_GATE + 2.1, inside=False)
    yield "D35"
    coat_expose(w, 4)
    w.tag("Photoresist", "mat", "pr", 27.4)
    yield "D36"
    w.develop()
    yield "D37"
    w.etch("eliner", 0.25, "iso", dz=0.125)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D38"
    epi(w, "epin", SRC_N + DRN_N)
    w.tag("n+ S/D epi (Si:P)", "mat", "epin", 8.2)
    w.note("In-situ P-doped Si grows only from the sheet ends (BDI below is dielectric)")
    yield "D39"
    w.strip("eliner")
    w.untag("Epi-block liner")
    yield "D40"
    w.deposit("eliner", 0.2)
    w.tag("Epi-block liner", "mat", "eliner", 8.2, Z_GATE + 2.1, inside=False)
    yield "D41"
    coat_expose(w, 5)
    w.tag("Photoresist", "mat", "pr", 8.2)
    yield "D42"
    w.develop()
    yield "D43"
    w.etch("eliner", 0.25, "iso", dz=0.125)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D44"
    epi(w, "epip", SRC_P + DRN_P)
    w.tag("p+ S/D epi (SiGe:B)", "mat", "epip", 27.4)
    w.note("In-situ B-doped SiGe: also strains the PMOS channels")
    yield "D45"
    w.strip("eliner")
    w.untag("Epi-block liner")
    yield "D46"
    w.note("Spike / millisecond (laser or flash) anneal: activates dopants, little diffusion")
    yield "D47"
    w.deposit("cesl", 0.3)
    w.tag("CESL (SiN)", "mat", "cesl", 17.8, inside=False)
    yield "D48"
    w.fill_planar("ild", Z_GATE + 4.0)
    w.tag("ILD0 oxide", "mat", "ild", 17.8)
    yield "D49"
    w.cmp(Z_GATE)
    w.untag("Gate hard mask")
    w.note("CMP removes the gate hard mask and opens the top of every dummy gate")
    yield "D50"

    # ================= replacement metal gate =================
    w.strip("asi")
    w.untag("Dummy gate (a-Si)", "Edge dummy gate (fin end)")
    yield "D51"
    w.etch("dox", 0.25, "iso", dz=0.125)
    yield "D52"
    g = w.mats.pop("sige")
    w.add_void(g)
    w.untag("SiGe (sacrificial)")
    w.note("SiGe removed from the fin sides (normal to the page): the sheets hang between inner spacers")
    yield "D53"
    w.deposit("hk", 0.2)
    w.tag("IL + HfO2", "mat", "hk", 5.8, Z_GATE - 1.0, inside=False)
    yield "D54"
    w.deposit("pwf", 0.26)
    w.voids = EMPTY
    w.tag("p-WFM (TiN)", "mat", "pwf", 25.0, Z_GATE - 1.5, inside=False)
    yield "D55"
    coat_expose(w, 6)
    w.tag("Photoresist", "mat", "pr", 27.4)
    yield "D56"
    w.develop()
    yield "D57"
    old = w.mats["pwf"]
    w.remove_in("pwf", [(X0, MID)])
    w.add_void(clean(old.difference(w.mats.get("pwf", EMPTY))).intersection(box(X0, Z_BDI, MID, Z_TOP)))
    w.strip("pr")
    w.untag("Photoresist")
    w.note("p-WFM removed from the NMOS gates, also from between the sheets")
    yield "D58"
    w.deposit("nwf", 0.26)
    w.voids = EMPTY
    w.tag("n-WFM (TiAlC + TiN)", "mat", "nwf", 5.8, Z_GATE - 1.5, inside=False)
    yield "D59"
    w.fill_planar("w", Z_GATE + 1.0)
    w.cmp(Z_GATE)
    w.tag("Gate fill (W)", "mat", "w", 10.6)
    yield "D60"
    w.etch(["w", "nwf", "pwf", "hk"], 2.0)
    yield "D61"
    w.deposit("gcap", 1.2)
    w.cmp(Z_GATE)
    w.tag("SiN gate cap", "mat", "gcap", 10.6)
    yield "D62"

    # ================= middle of line =================
    coat_expose(w, 7)
    w.tag("Photoresist", "mat", "pr", 17.8)
    yield "D63"
    w.develop()
    yield "D64"
    w.etch("ild", 12.0)
    w.etch("cesl", 0.35)
    w.note("Oxide etch stops on CESL, then a short CESL punch; gate caps and spacers survive")
    yield "D65"
    w.strip("pr")
    w.untag("Photoresist")
    yield "D66"
    w.deposit("titin", 0.15)
    w.react("titin", "tisi2", 0.15, 0.1, on=("epin", "epip"))
    w.tag("TiSi", "mat", "tisi2", xn, "bottom", inside=False)
    yield "D67"
    w.fill_planar("comd", Z_GATE + 1.0)
    w.cmp(Z_GATE)
    w.tag("Co contact (MD)", "mat", "comd", xn)
    yield "D68"
    w.etch(["comd", "titin"], 0.8)
    w.deposit("sic", 1.0)
    w.cmp(Z_GATE)
    yield "D69"
    w.deposit("sic", 0.3, 0.0)
    w.deposit("ild", 2.0, 0.0)
    z_v = w.top_of("ild")
    w.tag("MOL oxide", "mat", "ild", 18.0, z_v - 0.8)
    yield "D70"
    coat_expose(w, 8)
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "D71"
    w.develop()
    yield "D72"
    w.etch(["ild", "sic", "gcap"], 12.0)
    w.strip("pr")
    w.untag("Photoresist")
    w.note("Etch removes oxide and the SiN gate cap only where the via lands: VG over the channel")
    yield "D73"
    coat_expose(w, 9)
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "D74"
    w.develop()
    yield "D75"
    w.etch(["ild", "sic"], 12.0)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D76"
    w.deposit("titin", 0.1)
    w.fill_planar("w", z_v + 1.0)
    w.cmp(z_v)
    w.tag("VG", "mat", "w", 5.8, z_v - 1.0, inside=False)
    w.tag("VD", "mat", "w", 8.4, z_v - 1.0, inside=False)
    yield "D77"

    # ================= front-side BEOL =================
    w.deposit("sic", 0.3, 0.0)
    w.spin_coat("sicoh", 3.0, planarity=1.0)
    z_m0 = w.top_of("sicoh")
    w.tag("SiCOH low-k", "mat", "sicoh", 18.0)
    w.note("PECVD SiCOH (k ~2.7 to 3.0) on a SiCN etch-stop")
    yield "D78"
    coat_expose(w, 10)
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "D79"
    w.develop()
    yield "D80"
    w.etch(["sicoh", "sic"], 3.4)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D81"
    w.deposit("bliner", 0.15)
    w.fill_planar("cu", z_m0 + 0.8)
    w.tag("Barrier + liner", "mat", "bliner", 1.9, z_m0 - 1.5, inside=False)
    yield "D82"
    w.cmp(z_m0)
    w.deposit("sic", 0.3, 0.0)
    w.tag("M0 (Cu)", "mat", "cu", 18.0)
    yield "D83"
    z_s = w.top_of("sic")
    w.spin_coat("sicoh", 5.0, planarity=1.0)
    z_m1 = w.top_of("sicoh")
    w.deposit("tinhm", 0.6, 0.0)
    w.tag("TiN hard mask", "mat", "tinhm", 18.0)
    yield "D84"
    coat_expose(w, 11)
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "D85"
    w.develop()
    yield "D86"
    w.etch("tinhm", 0.7)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D87"
    coat_expose(w, 12)
    w.tag("Photoresist", "mat", "pr", 9.0)
    yield "D88"
    w.develop()
    yield "D89"
    w.etch("sicoh", 2.5)
    yield "D90"
    w.strip("pr")
    w.untag("Photoresist")
    w.etch("sicoh", 3.0)
    w.etch("sic", 0.35)
    w.note("Trench etch through the TiN openings deepens the via holes onto M0")
    yield "D91"
    w.deposit("bliner", 0.15)
    w.fill_planar("cu", z_m1 + 1.2)
    yield "D92"
    w.cmp(z_m1)
    w.untag("TiN hard mask")
    w.deposit("sic", 0.3, 0.0)
    w.tag("M1 (Cu)", "mat", "cu", 16.2, z_m1 - 1.0)
    w.tag("V0", "mat", "cu", 16.2, z_s + 0.8, inside=False)
    yield "D93"
    z0 = w.top_of("sic")
    w.spin_coat("sicoh", 6.0, planarity=1.0)
    z2 = w.top_of("sicoh")
    carve(w, ["sicoh"], M2, z2 - 3.5, z2 + 1)
    carve(w, ["sicoh", "sic"], V1, z0 - 0.35, z2 - 3.4)
    w.deposit("bliner", 0.15)
    w.fill_planar("cu", z2 + 1.0)
    w.cmp(z2)
    w.deposit("sic", 0.3, 0.0)
    w.tag("M2 (Cu)", "mat", "cu", 20.0, z2 - 1.5)
    w.note("Same dual-damascene sequence as V0/M1 (D84 to D93)")
    yield "D94"
    z0 = w.top_of("sic")
    w.spin_coat("sicoh", 7.0, planarity=1.0)
    z3 = w.top_of("sicoh")
    carve(w, ["sicoh"], M3, z3 - 4.0, z3 + 1)
    carve(w, ["sicoh", "sic"], V2, z0 - 0.35, z3 - 3.9)
    w.deposit("bliner", 0.2)
    w.fill_planar("cu", z3 + 1.0)
    w.cmp(z3)
    w.tag("Upper metals (schematic)", "mat", "cu", 2.9, z3 - 2.0, inside=False)
    w.note("Drawn as one thick level; a real chip has ~15 or more, thicker toward the top")
    yield "D95"
    w.deposit("bond", 2.5, 0.0)
    w.cmp(w.top_of("bond") - 0.5)
    w.tag("Bonding dielectric", "mat", "bond", 18.0)
    yield "D96"

    # ================= bonding, flip, backside =================
    zt = w.top_of("bond")
    w.add("carrier", box(X0, zt, X1, zt + 6.0))
    w.tag("Carrier wafer", "mat", "carrier", 18.0, "bottom")
    w.note("Fusion bonding at room temperature, then an anneal (~300 to 400 °C) strengthens the bond")
    yield "D97"
    w.flip()
    w.overlay.nodiff = True
    w.untag("p-type Si wafer (300 mm)")
    w.tag("Original substrate (now on top)", "mat", "si", 18.0, "top")
    w.note("Wafer turned over: the original substrate is now on top; all later work is on the back")
    yield "D98"
    w.cmp(5.0)
    w.note("Grinding removes most of the ~775 um substrate (drawn shortened)")
    yield "D99"
    w.etch("si", 12.0)
    w.untag("Original substrate (now on top)")
    w.note("CMP and a selective wet Si etch (e.g. TMAH) stop on the SiGe etch-stop layer")
    yield "D100"
    w.etch("esl", 1.2)
    w.untag("SiGe etch-stop layer")
    yield "D101"
    w.etch("si", 2.5)
    w.untag("Si cap")
    w.note("Si cap removed selectively; BDI, STI and the SiGe placeholders stand out")
    yield "D102"
    w.fill_planar("ild", 4.5)
    w.tag("Backside dielectric", "mat", "ild", 18.0, 1.5)
    yield "D103"
    w.cmp(-Z_ESL - 0.2)
    yield "D104"
    w.strip("plh")
    w.untag("SiGe placeholder")
    w.note("Selective SiGe etch empties the placeholders: holes land on the sources, self-aligned")
    yield "D105"
    zc = -Z_ESL - 0.2
    w.deposit("titin", 0.12)
    w.react("titin", "tisi2", 0.12, 0.08, on=("epin", "epip"))
    w.fill_planar("w", zc + 1.0)
    w.cmp(zc)
    w.tag("Backside contact (to source)", "mat", "w", 3.4, inside=False)
    yield "D106"
    w.deposit("sic", 0.3, 0.0)
    w.spin_coat("sicoh", 3.0, planarity=1.0)
    zb0 = w.top_of("sicoh")
    yield "D107"
    coat_expose(w, 13)
    w.tag("Photoresist", "mat", "pr", 18.0)
    yield "D108"
    w.develop()
    yield "D109"
    w.etch(["sicoh", "sic"], 3.4)
    w.strip("pr")
    w.untag("Photoresist")
    yield "D110"
    w.deposit("bliner", 0.15)
    w.fill_planar("cu", zb0 + 0.8)
    w.cmp(zb0)
    w.tag("BM0: VSS rail", "mat", "cu", 8.2)
    w.tag("BM0: VDD rail", "mat", "cu", 27.4)
    yield "D111"
    w.deposit("sic", 0.3, 0.0)
    z0 = w.top_of("sic")
    w.spin_coat("sicoh", 7.0, planarity=1.0)
    zb1 = w.top_of("sicoh")
    carve(w, ["sicoh"], BM1, zb1 - 4.5, zb1 + 1)
    carve(w, ["sicoh", "sic"], [(7.6, 8.8), (27.0, 28.2)], z0 - 0.35, zb1 - 4.4)
    w.deposit("bliner", 0.2)
    w.fill_planar("cu", zb1 + 1.0)
    w.cmp(zb1)
    w.tag("BM1 (thick power grid)", "mat", "cu", 27.4, zb1 - 1.5)
    yield "D112"
    w.deposit("nitride", 1.0, 0.0)
    w.spin_coat("polyimide", 3.5, planarity=1.0)
    w.tag("Passivation (SiN)", "mat", "nitride", 18.0)
    w.tag("Polyimide", "mat", "polyimide", 18.0)
    yield "D113"
    w.remove_in("polyimide", [PAD])
    w.etch("nitride", 1.1)
    w.note("Photosensitive polyimide opened over the pad, then the SiN is etched")
    yield "D114"
    w.deposit("ubm2", 0.3, 0.6)
    w.tag("UBM / seed", "mat", "ubm2", 27.4, inside=False)
    yield "D115"
    w.spin_coat("pr", 9.0, planarity=1.0)
    w.expose(MK[14])
    w.develop()
    w.overlay.exposure = False
    w.tag("Thick resist", "mat", "pr", 18.0)
    yield "D116"
    ztop = w.top_of("ubm2")
    w.add("cu", box(BUMP[0], zb1, BUMP[1], ztop + 5.0).intersection(w.air()))
    w.add("snag", box(BUMP[0], ztop + 5.0, BUMP[1], ztop + 7.0).intersection(w.air()))
    w.tag("Cu pillar", "mat", "cu", 27.4, ztop + 2.5)
    w.tag("SnAg cap", "mat", "snag", 27.4)
    yield "D117"
    w.strip("pr")
    w.untag("Thick resist")
    w.remove_in("ubm2", [(X0, BUMP[0]), (BUMP[1], X1)])
    w.reflow_ball("snag", "cu")
    w.note("Resist strip, seed etch outside the pillar, solder reflow")
    yield "D118"
    w.note("Front: devices and signal wiring on a carrier. Back: power contacts, rails, bump")
    yield "D119"
