"""One fixed color and hatch per material, shared by all three flows.

Solid materials are geometry regions. Dopant regions are overlays that are
always clipped to silicon when drawn.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Material:
    key: str
    name: str
    color: str
    hatch: str = ""
    edge: str = "#444444"


SOLIDS = {m.key: m for m in [
    Material("si", "Si substrate (p-type)", "#d9d5cc", ""),
    Material("oxide", "SiO2 (thermal)", "#fff2b3", "", "#b59b2e"),
    Material("box", "SiO2 (buried, BOX)", "#ffe680", "||", "#b59b2e"),
    Material("usg", "USG (undoped CVD oxide)", "#e5f0d0", "+", "#7c9a4a"),
    Material("bpsg", "BPSG", "#cfe6b8", "xx", "#6f8f4f"),
    Material("psg", "PSG", "#c7e6dd", "//", "#4f8f7a"),
    Material("nitride", "Si3N4 (nitride)", "#7cc47c", "", "#2e6b2e"),
    Material("poly", "Polysilicon", "#e8836f", "\\\\", "#8c3a2a"),
    Material("asi", "Amorphous Si (a-Si)", "#f2b3a5", "\\\\\\", "#8c3a2a"),
    Material("pr", "Photoresist (unexposed)", "#f29bd4", "", "#9c3d7c"),
    Material("pr_x", "Photoresist (exposed)", "#fbe0f1", "//", "#c97fb0"),
    Material("titin", "Ti/TiN", "#a08cd2", "", "#4b3a7a"),
    Material("tisi2", "TiSi2", "#6a4fa3", "", "#2c1f4d"),
    Material("cosi2", "CoSi2", "#3f5d8c", "", "#1d2c45"),
    Material("co", "Co (unreacted)", "#8aa5c9", "--", "#1d2c45"),
    Material("w", "Tungsten (W)", "#6e6e6e", "", "#222222"),
    Material("alcu", "Al-Cu(-Si) alloy", "#b9c6d6", "", "#4d5d70"),
    Material("tatan", "Ta/TaN", "#5e4b8b", "", "#2a1f40"),
    Material("cu", "Copper (Cu)", "#d98c4a", "", "#7a4618"),
    Material("sic", "SiC (seal / etch stop)", "#36545c", "", "#16252a"),
    Material("sod", "SOD low-k dielectric", "#eaf5fb", "--", "#6a9bb3"),
    Material("teos", "PE-TEOS cap", "#dcecc4", "|", "#7c9a4a"),
    Material("polyimide", "Polyimide", "#f0b75a", "", "#8a5a12"),
    Material("ubm", "UBM (Cr/Cu/Au)", "#c9a227", "", "#5c4a10"),
    Material("pbsn", "Pb-Sn solder", "#9da3ad", "++", "#3c4048"),
    # ---- Flow D (GAA nanosheet, backside power) ----
    Material("carrier", "Carrier Si wafer (bonded)", "#cfcac0", "\\\\", "#6b665c"),
    Material("esl", "SiGe etch-stop layer", "#c9b6e4", "\\\\", "#5b3f86"),
    Material("sige_hi", "SiGe, high Ge (~55 to 60%)", "#e9c46a", "xx", "#8a6a12"),
    Material("sige", "SiGe, ~25 to 30% Ge (sacrificial)", "#f6e3b4", "--", "#a5822a"),
    Material("dox", "Dummy gate oxide (SiO2)", "#fff7cc", "", "#b59b2e"),
    Material("ghm", "Gate hard mask (SiN/SiO2)", "#9fd39f", "|", "#2e6b2e"),
    Material("spacer", "Low-k spacer and BDI (SiOCN)", "#b7e1cd", "", "#2f7a5a"),
    Material("inner", "Inner spacer (SiN)", "#4f9f5f", "", "#1f4f2a"),
    Material("plh", "SiGe placeholder (backside contact)", "#d7b8f0", "//", "#6a3d9a"),
    Material("eliner", "SiN epi-block liner", "#a8dca8", "", "#2e6b2e"),
    Material("epin", "n+ S/D epi (Si:P)", "#3567ae", "", "#183058"),
    Material("epip", "p+ S/D epi (SiGe:B)", "#c0392b", "", "#5e1a13"),
    Material("cesl", "SiN contact etch stop (CESL)", "#62b062", "", "#245a24"),
    Material("ild", "ILD oxide (flowable CVD)", "#e6f2e1", "//", "#6f8f4f"),
    Material("hk", "Interfacial SiO2 + HfO2 (high-k)", "#ffcf33", "", "#8a6a00"),
    Material("pwf", "p work-function metal (TiN)", "#9b7fd1", "", "#3f2a73"),
    Material("nwf", "n work-function metal (TiAlC) + TiN", "#46a0a3", "", "#1b4f51"),
    Material("gcap", "SiN gate cap (self-aligned)", "#7bc67b", "\\\\", "#2e6b2e"),
    Material("comd", "Cobalt (Co) contact", "#7d96bd", "", "#1d2c45"),
    Material("sicoh", "SiCOH low-k (k ~2.7 to 3.0)", "#eef7fc", "--", "#6a9bb3"),
    Material("tinhm", "TiN metal hard mask", "#b8a6e0", "xx", "#4b3a7a"),
    Material("bliner", "TaN barrier + Co/Ru liner", "#5e4b8b", "", "#2a1f40"),
    Material("bond", "Bonding dielectric (SiO2/SiCN)", "#f6ead0", "++", "#9a7f3a"),
    Material("ubm2", "UBM (Ti/Cu seed)", "#c9a227", "", "#5c4a10"),
    Material("snag", "SnAg solder cap", "#a7adb7", "++", "#3c4048"),
]}

DOPANTS = {m.key: m for m in [
    Material("oxy", "Implanted oxygen (Si + O)", "#f3ead0", "xxx", "#b59b2e"),
    Material("pepi", "P-epi", "#ece2c6", ""),
    Material("pwell", "P-well", "#f6cfc8", "", "#b0655a"),
    Material("chstop", "p+ channel stop", "#e8a19a", "\\\\", "#9c3b30"),
    Material("nwell", "N-well", "#c8dcf0", "", "#4f7aa8"),
    Material("vtn", "VT adjust (NMOS)", "#f0a8a0", "---", "#9c3b30"),
    Material("vtp", "VT adjust (PMOS)", "#9cbfe3", "|||", "#2f5a8a"),
    Material("nminus", "n- (LDD)", "#7fa7dc", "", "#2f5a8a"),
    Material("pminus", "p- (LDD)", "#ec9389", "", "#9c3b30"),
    Material("nplus", "n+ source/drain", "#3567ae", "", "#183058"),
    Material("pplus", "p+ source/drain", "#c0392b", "", "#5e1a13"),
]}

# Painter order: later entries draw on top.
SOLID_ORDER = list(SOLIDS)
DOPANT_ORDER = list(DOPANTS)

# Relative ion stopping per unit drawn thickness (Si = 1). Resist stops less
# per micron than Si, nitride more. Used only to decide where ions land.
STOPPING = {"pr": 0.6, "pr_x": 0.6, "nitride": 1.3, "oxide": 1.0, "usg": 1.0,
            "poly": 1.0, "asi": 1.0, "si": 1.0, "box": 1.0}

