# Tungsten CVD

**What it is.** Conformal deposition of W from WF6, used to fill contacts and vias (plugs) and local interconnect lines [Xiao; Plummer].

**Chemistry.**
- Nucleation: 2 WF6 + 3 SiH4 → 2 W + 3 SiF4 + 6 H2 (or B2H6-based pulsed nucleation layer), a few nm.
- Bulk fill: WF6 + 3 H2 → W + 6 HF, about 390 to 475 °C, tens of Torr.

**Why a liner.** Ti (glue, lowers contact resistance by reducing native oxide) + TiN (barrier against WF6 and F attacking Ti and Si; nucleation surface). Without TiN: "volcanoes" (Ti fluorination blows up the film) and Si encroachment.

**Fill rule.** A conformal film closes an opening of width w when t ≥ w/2 (minus the liner); a seam (keyhole) often remains along the centre.

**Uses.** Contacts and vias in Flow B (B29, B36, B42), contacts and W local interconnect in Flow C (C111); the top via in Flow B is Al-filled instead (B48).

**After deposition.** W CMP (see [cmp.md](cmp.md)) removes the blanket film.

**Defects.** Keyhole seams opened by CMP, volcanoes, high film stress, fluorine contamination, plug recess.

**Resistivity.** About 5.5 µΩ·cm in bulk, about 8 to 15 µΩ·cm in thin plugs (grain and liner effects).
