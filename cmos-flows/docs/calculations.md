# Worked problems

Constants: q = 1.602×10⁻¹⁹ C, k = 8.617×10⁻⁵ eV/K, ε0 = 8.854×10⁻¹² F/m, F = 96 485 C/mol. Material values are *typical*; check your lecture's tables for exam numbers. References: [Plummer], [Campbell], [Xiao], [Sze].

---

## 1. Thermal oxidation (Deal-Grove)

**Model.** x² + A·x = B·(t + τ), so t = (x² + A·x)/B − τ.

Typical constants for (100) Si [Plummer; Campbell; Deal and Grove 1965]:

| Ambient, T | A (µm) | B (µm²/h) | τ (h) |
|---|---|---|---|
| Dry O2, 1000 °C | 0.165 | 0.0117 | 0.37 |
| Dry O2, 1100 °C | 0.090 | 0.027 | 0.076 |
| Wet (H2O), 1000 °C | 0.226 | 0.287 | 0 |
| Wet (H2O), 1100 °C | 0.11 | 0.51 | 0 |

**Problem 1a: LOCOS field oxide (A11).** Grow 0.6 µm in steam at 1000 °C.
t = (0.6² + 0.226 × 0.6)/0.287 = (0.36 + 0.136)/0.287 = **1.73 h**.
In dry O2 at 1000 °C the same oxide would take (0.36 + 0.099)/0.0117 − 0.37 ≈ 39 h: this is why LOCOS uses steam.

**Problem 1b: thick dry oxide.** 0.1 µm dry at 1100 °C: t = (0.01 + 0.009)/0.027 − 0.076 = 0.70 − 0.076 = **0.63 h (38 min)**.

**Problem 1c: gate oxide and the limit of the model.** 20 nm dry at 1000 °C: (0.0004 + 0.0033)/0.0117 − 0.37 = 0.316 − 0.37 < 0. The negative result shows that Deal-Grove cannot describe the fast initial growth of thin dry oxides (the τ term was fitted to account for an initial ~20 to 25 nm layer). Thin oxides are calibrated empirically (or with the Massoud model).

**Problem 1d: linear vs parabolic regime.** For x ≪ A: x ≈ (B/A)·t (reaction-limited). For x ≫ A: x ≈ √(B·t) (diffusion-limited). With A = 0.226 µm (wet 1000 °C), a 1 µm oxide is mostly in the parabolic regime.

---

## 2. Silicon consumption and LOCOS geometry

Consumption ratio 0.44 (from molar volumes: N(SiO2) = 2.2×10²² cm⁻³, N(Si) = 5.0×10²² cm⁻³; 2.2/5.0 = 0.44).

**Problem 2a.** 0.6 µm LOCOS: Si consumed 0.264 µm; oxide stands 0.336 µm above the original surface (A11).
**Problem 2b.** After stripping a 40 nm pad oxide grown at the start, the active surface lies 0.44 × 40 = 17.6 nm below the original wafer surface.
**Problem 2c (SOI).** A 50 nm SOI film receives 15 nm screen oxide + 15 nm pad oxide + 15 nm sacrificial oxide + 2 nm gate oxide (C7, C16, C31, C48). Si consumed = 0.44 × 47 ≈ 21 nm: only about 29 nm of the film remains if no epi is added: hence C5.

---

## 3. Ion implantation

**Dose and time.** Q = I·t/(q·A).
**Problem 3a.** 3×10¹² cm⁻² phosphorus on a 150 mm wafer (A = 177 cm²) at 10 µA: t = Q·q·A/I = 3×10¹² × 1.6×10⁻¹⁹ × 177 / 10⁻⁵ = **8.5 s**.

**Gaussian profile.** Np = Q/(√(2π)·ΔRp); junction depth xj = Rp + ΔRp·√(2·ln(Np/NB)).
**Problem 3b.** Boron, 30 keV (Rp ≈ 0.098 µm, ΔRp ≈ 0.037 µm), Q = 1×10¹⁵ cm⁻², into an N-well of NB = 1×10¹⁶ cm⁻³.
Np = 10¹⁵/(2.507 × 3.7×10⁻⁶) = 1.08×10²⁰ cm⁻³; ln(1.08×10⁴) = 9.29; √18.6 = 4.31; xj = 0.098 + 0.037 × 4.31 = **0.257 µm** (as implanted, before anneal).

**Masking.** Required mask thickness d ≥ Rp(mask) + m·ΔRp(mask), m ≈ 4 to 6.
**Problem 3c.** P at 150 keV has Rp ≈ 0.4 µm, ΔRp ≈ 0.1 µm in resist (approximate). With m = 6, d ≥ 1.0 µm: a 1.2 µm resist suffices (A14).

**Threshold shift of a shallow implant.** ΔVT ≈ q·Q/Cox (Q inside the depletion region).
**Problem 3d.** B 5×10¹¹ cm⁻², tox = 5 nm: Cox = 6.9×10⁻⁷ F/cm²; ΔVT = 1.6×10⁻¹⁹ × 5×10¹¹ / 6.9×10⁻⁷ = **+0.12 V** (B13).

**SIMOX.** BOX thickness ≈ Q(O)/(4.4×10²² cm⁻³). Q = 1.8×10¹⁸ cm⁻² → 0.41 µm (C2).

---

## 4. Diffusion length and thermal budget

**Problem 4a.** N-well drive-in, D(P, 1150 °C) ≈ 1×10⁻¹² cm²/s, 5 h: √(Dt) = √(1.8×10⁻⁸) = 1.3×10⁻⁴ cm = 1.3 µm (A20).
**Problem 4b.** Spike anneal: effective time about 1 s at 1050 °C, D(B) ≈ 2×10⁻¹⁴ cm²/s (intrinsic, approximate): √(Dt) ≈ 1.4 nm, compared with tens of nm for a 30 min furnace anneal at 1000 °C. This is the reason for RTA and spike anneals (B24, C86). Transient enhanced diffusion can make the real value several times larger.

---

## 5. Sheet resistance

Rs = ρ/t (uniform film), or Rs ≈ 1/(q·μ·Q) for a fully activated implanted layer. Resistance of a line R = Rs·(L/W) (number of squares).

**Problem 5a.** 400 nm n+ poly, ρ = 1 mΩ·cm: Rs = 10⁻³/4×10⁻⁵ = **25 Ω/sq** (A25).
**Problem 5b.** As 3×10¹⁵ cm⁻², μ ≈ 100 cm²/V·s (heavily doped): Rs ≈ 1/(1.6×10⁻¹⁹ × 100 × 3×10¹⁵) = **21 Ω/sq**.
**Problem 5c.** C54 TiSi2 75 nm, ρ = 15 µΩ·cm: Rs = 15×10⁻⁶/7.5×10⁻⁶ = **2 Ω/sq** (B25).
**Problem 5d.** A poly gate line 0.25 µm wide and 20 µm long: unsilicided (25 Ω/sq) 80 squares → 2 kΩ; with TiSi2 (2 Ω/sq) → 160 Ω.
**Problem 5e (silicide consumption).** Si consumed per nm metal: Ti → TiSi2 2.27, Co → CoSi2 3.64, Ni → NiSi 1.83. 10 nm Co consumes 36 nm Si and gives about 35 nm CoSi2 (C89).

---

## 6. RC delay: Al/SiO2 versus Cu/low-k

Simple model for a line of length L, width W, thickness T, spacing S to neighbours, height H to planes above and below:
R = ρ·L/(W·T), C ≈ 2·k·ε0·L·(T/S + W/H).

**Problem 6.** L = 1 mm, W = S = 0.25 µm, T = H = 0.5 µm.

| | ρ (µΩ·cm) | k | R (Ω) | C (fF) | RC (ps) |
|---|---|---|---|---|---|
| Al-Cu / SiO2 | 3.3 | 4.0 | 264 | 177 | 46.7 |
| Cu (with barrier) / low-k | 2.2 | 2.7 | 176 | 120 | 21.1 |

Workings (Al): R = 3.3×10⁻⁸ × 10⁻³ / (0.25×10⁻⁶ × 0.5×10⁻⁶) = 264 Ω; C = 2 × 4 × 8.854×10⁻¹² × 10⁻³ × (2 + 0.5) = 1.77×10⁻¹³ F.
Ratio 21.1/46.7 ≈ **0.45**: the main motivation for Flow C. (Effective k of the full stack is higher than the bulk SOD value because of SiC and the TEOS cap.)

---

## 7. CMP (Preston equation)

RR = Kp·P·v.
**Problem 7a.** Kp = 1×10⁻¹³ Pa⁻¹, P = 30 kPa (about 4.4 psi), v = 1 m/s: RR = 3 nm/s = **180 nm/min** (B11).
**Problem 7b.** STI overfill: 0.8 µm oxide above nitride must be removed with 20 % over-polish at 180 nm/min: t = 0.8×1.2/0.18 ≈ **5.3 min**.
**Problem 7c.** Halving the down-force for a weak low-k (C135) halves the removal rate; to keep throughput, the velocity or Kp (slurry chemistry) must rise.

---

## 8. Electromigration (Black's equation)

MTTF = A·J⁻ⁿ·exp(Ea/kT); typical n ≈ 1 to 2, Ea ≈ 0.5 to 0.8 eV for Al-Cu (grain boundary), about 0.8 to 1.0 eV for Cu (Cu/cap interface) [Plummer; Campbell].

**Problem 8.** A Cu line test at 250 °C and 2 MA/cm² gives MTTF = 10 h. Predict the lifetime at 105 °C and 0.5 MA/cm² (n = 2, Ea = 0.9 eV).
Current factor: (2/0.5)² = 16.
Temperature factor: exp[(0.9/8.617×10⁻⁵)·(1/378 − 1/523)] = exp(10 444 × 7.34×10⁻⁴) = exp(7.66) ≈ 2.1×10³.
Acceleration ≈ 16 × 2.1×10³ ≈ 3.4×10⁴ → MTTF ≈ **3.4×10⁵ h (about 39 years)**.

**Problem 8b (step coverage).** A sidewall with 40 % coverage carries J/0.4 = 2.5 × J; with n = 2 the local lifetime drops by 2.5² ≈ 6× (A52).

---

## 9. Electroplating (Faraday)

d = I·t·M/(n·F·ρ·A).
**Problem 9.** 1 µm Cu on 1 cm²: mass 8.96×10⁻⁴ g; moles 1.41×10⁻⁵; charge 2 × 96 485 × 1.41×10⁻⁵ = **2.7 C/cm²**. At 10 mA/cm²: 270 s (4.5 min).

---

## 10. Lithography

R = k1·λ/NA; DOF = k2·λ/NA².
**Problem 10a.** i-line, NA = 0.45, k1 = 0.8: R = 0.65 µm (Flow A end). KrF, NA = 0.75, k1 = 0.4: R = 132 nm (C54).
**Problem 10b.** DOF for KrF NA = 0.75, k2 = 0.5: 0.5 × 248/0.5625 = 220 nm: any topography above about 0.1 to 0.2 µm uses a large part of the focus budget, which is why every level in Flows B and C is polished.

---

## 11. Gate capacitance

Cox = εox/tox = 3.9 × 8.854×10⁻¹⁴ F/cm / tox.

| tox | Cox (F/cm²) | Flow |
|---|---|---|
| 20 nm | 1.73×10⁻⁷ | A |
| 4 nm | 8.6×10⁻⁷ | B |
| 2 nm | 1.73×10⁻⁶ | C |

**Problem 11.** A 0.25 µm × 10 µm gate with 4 nm oxide: C = 8.6×10⁻³ F/m² × 2.5×10⁻¹² m² ≈ 22 fF (B15).
