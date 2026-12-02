# Electrochemical plating of copper (ECP)

**What it is.** The wafer (with a conductive Cu seed) is the cathode in an acid copper sulphate bath: Cu²⁺ + 2e⁻ → Cu. A copper anode replenishes the ions [Xiao; Plummer; Campbell].

**Bath.** CuSO4 + H2SO4 + Cl⁻ (tens of ppm) + organic additives:
- **Suppressor** (polyethylene glycol type, with Cl⁻): adsorbs on the field and inhibits deposition;
- **Accelerator** (for example SPS): catalyses deposition; accumulates at feature bottoms as their area shrinks;
- **Leveler**: suppresses plating on protrusions and over dense, already filled arrays.

**Superfill.** The interaction of these additives makes trenches and vias fill from the bottom up without voids (bottom-up or "superconformal" fill).

**Faraday's law.** Mass m = (I·t·M)/(n·F); thickness d = I·t·M/(n·F·ρ·A). Example: 1 µm over 1 cm² needs about 2.7 C (see [calculations.md](../calculations.md)).

**Sequence in Flow C.** Barrier (TaN/Ta) → Cu seed PVD → ECP → anneal → CMP (C131 to C135 and later levels).

**Anneal / self-annealing.** As-plated fine grains recrystallize (at room temperature over hours, or by a 100 to 400 °C anneal), lowering resistivity by about 10 to 20 % and stabilizing the film before CMP.

**Defects.** Voids and seams (poor seed coverage, wrong additive balance), pits, overplating bumps, impurity incorporation (C, S, Cl), edge-bevel Cu contamination (removed by edge-bevel clean).
