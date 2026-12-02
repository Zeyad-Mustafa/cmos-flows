# Ion implantation

**What it is.** Dopant ions are accelerated (from below 1 keV to several MeV) and shot into the wafer. Dose Q (ions/cm²) is measured as integrated beam current: Q = I·t / (q·A). Energy sets the depth [Xiao; Plummer].

**Profile.** To first order Gaussian: N(x) = Q/(√(2π)·ΔRp) · exp(−(x − Rp)²/(2ΔRp²)), peak Np = Q/(√(2π)·ΔRp) ≈ 0.4·Q/ΔRp. Light ions (B) have long tails; heavy ions (As, Sb) short ranges.

**Masking.** A layer of thickness d blocks the implant if d ≥ Rp + m·ΔRp (m about 4 to 6) in that material. In the flows, resist, nitride, gate poly, LOCOS, and STI serve as masks; gate + spacers make the S/D implants self-aligned.

**Implants in the flows.**

| Implant | Species | Dose (cm⁻², typical) | Energy (typical) | Steps |
|---|---|---|---|---|
| SIMOX | O+ | 10¹⁷ to 2×10¹⁸ | 150 to 200 keV, hot wafer | C2 |
| Wells (retrograde) | P, B | 10¹² to 10¹³ | 100 keV to 1 MeV | A18, B3, B5, C36, C43 |
| Channel stop | B | 10¹³ to 10¹⁴ | 25 to 100 keV | A10 |
| VT adjust | B/BF2/In or As/P | 10¹¹ to 10¹³ | 5 to 60 keV | B13, B14, C37, C44 |
| LDD / extension | As, Sb, BF2 | 10¹³ to 10¹⁵ | 1 to 40 keV | B19, B21, C64, C70 |
| S/D | As, B, BF2 | 2×10¹⁵ to 5×10¹⁵ | 1 to 60 keV | A36, A41, B23, B24, C78, C84 |

**Channeling.** Ions entering along crystal axes go deep; prevented by 7° tilt, screen oxides, pre-amorphization, or heavy molecular ions (BF2).

**Damage and anneal.** Each ion displaces many atoms; high doses amorphize; anneal (furnace, RTA, spike) regrows the crystal and activates dopants. Transient enhanced diffusion from excess interstitials. In thin SOI, full amorphization must be avoided (no seed for regrowth).

**Equipment.** Medium-current, high-current, and high-energy implanters; SIMOX uses dedicated high-current oxygen implanters.
