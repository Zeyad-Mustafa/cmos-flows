# Wet and dry etch

**Wet etch.** Chemical dissolution, normally isotropic (undercut ≈ film thickness), highly selective, cheap. Used for blanket strips and cleans in the flows:

| Etchant | Removes | Typical | Steps |
|---|---|---|---|
| HF (dilute or buffered) | SiO2 | 1:50 to 1:100, or BOE 6:1 | A12, A21, A23, B12, C29b, C46 |
| Hot H3PO4 | Si3N4 | 150 to 180 °C | A12, B12, C29a |
| SC-1 / SC-2 / piranha | particles, metals, organics | 70 to 150 °C | cleans, front end only |
| SC-1 or H2SO4/H2O2 | unreacted Ti, TiN, Co | | B25, C90 |
| KOH / TMAH | Si (anisotropic on crystal planes) | | not used here |

**Dry (plasma) etch.** Ions and radicals; ion bombardment gives directionality (anisotropy), sidewall passivation by polymer protects the walls [Xiao; Plummer].

| Material | Typical chemistry | Steps |
|---|---|---|
| Si3N4 | CF4/O2, CHF3/O2 | A8, B9, C22 |
| Si (trench, gate) | Cl2/HBr/O2 | B9, B17, C24, C56 |
| SiO2 / BPSG / PSG / low-k | CF4/CHF3/C4F8/Ar(/CO/O2) | A50, B28, B35, C98, C128 |
| Al-Cu | Cl2/BCl3 (+ N2/CHF3) | A56, B32 |
| SiC | fluorocarbon/O2 | C128, C164a |
| Organic low-k | N2/H2 or O2-based | C122 (organic SOD) |

**Figures of merit.** Etch rate, selectivity (target:mask, target:stop layer), anisotropy A = 1 − (lateral rate / vertical rate), uniformity, loading (pattern-density dependence), endpoint detection (optical emission, interferometry).

**Defects.** Undercut, notching, micro-trenching, stringers (poly at LOCOS steps), aspect-ratio-dependent etch and etch stop, plasma charging damage, Al corrosion (Cl residues), low-k sidewall damage.

**Copper cannot be plasma-etched** at practical temperatures (non-volatile halides), which is why Cu uses damascene (Flow C).
