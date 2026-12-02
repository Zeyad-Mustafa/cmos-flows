# Flow A vs Flow B vs Flow C

Each row: what each flow uses, and why it changed. Step IDs point to the sections in the flow pages.

| Module | Flow A (1980s, 3 to 0.8 µm) | Flow B (1990s, 0.8 to 0.18 µm) | Flow C (2000s, ≤ 0.13 µm) | Why it changed |
|---|---|---|---|---|
| Substrate | p-type CZ wafer (A1) | p-epi on p (or p+) wafer (B1) | SOI by SIMOX + epi (C1 to C5) | Epi: latch-up immunity, clean surface. SOI: lower junction capacitance, no latch-up, full isolation. |
| Isolation | LOCOS + p+ channel stop (A10, A11) | STI: trench, liner, HDP fill, CMP (B9 to B12) | STI etched to the BOX (C24 to C29b) | Bird's beak wastes area and limits pitch to about 1 µm; STI has vertical walls; CMP made STI possible. |
| Wells | single N-well, drive-in hours at 1000 to 1200 °C (A18, A20) | twin wells, retrograde high-energy implants (B3, B5) | shallow wells in the SOI film, same mask as VT (C36, C43) | Independent NMOS/PMOS optimization, lower thermal budget, latch-up control. |
| VT adjust | none separate (set by substrate/well) | separate masks for NMOS and PMOS (B13, B14) | shares the well masks (C37, C44) | Tighter VT control as supply voltage fell. |
| Gate dielectric | dry oxide 15 to 70 nm (A24) | dry or nitrided oxide 15 to 3 nm (B15) | nitrided oxide about 2 nm (C48) | Higher Cox for drive current; nitrogen blocks boron from p+ gates. |
| Gate electrode | n+ poly for both devices (A25) | poly, often dual (n+ / p+) (B15, B23, B24) | a-Si crystallized to poly, dual-doped (C49, C59) | Surface-channel PMOS; smooth a-Si for CD control. |
| LDD | none | n- (As) and p- (BF2) LDD (B19, B21) | very shallow extensions (Sb, BF2) + halos (C64, C70) | Hot-carrier reliability, then short-channel control. |
| Spacer | none | CVD oxide (B22) | oxide liner + nitride (C72, C73) | Offset for S/D implants and silicide; nitride survives HF cleans. |
| S/D anneal | furnace 900 to 1000 °C (A43) | RTA 1000 to 1050 °C, seconds (B24) | spike anneal (C86) | Shallower junctions need less diffusion (√(Dt)). |
| Silicide | none | TiSi2 salicide (B25) | CoSi2 salicide with TiN cap (C87 to C90) | Lower S/D and gate resistance; TiSi2 suffers the narrow-line effect below about 0.25 µm. |
| PMD | barrier nitride + BPSG, reflow (A44 to A46) | nitride + BPSG, reflow (B26) | CESL nitride + HDP PSG, CMP (C91 to C93) | Lower thermal budget (silicide, shallow junctions); CMP replaces reflow. |
| Contact | wine-glass contact filled by sputtered Al (A50, A52) | Ti/TiN + W plug, W CMP (B28, B29) | Ti/TiN + W plugs and W local interconnect (C98 to C112) | Small, deep contacts cannot be filled by sputtered Al; LI saves Metal 1 area. |
| Interconnect metal | 1 level Al-Cu-Si, subtractive etch (A52 to A56) | 4 levels Al-Cu with TiN ARC, W vias, Al top via (B30 to B50) | 5 levels Cu, dual damascene, Ta/TaN barrier (C113 to C186) | Cu: about 40 % lower resistivity, better electromigration; damascene because Cu cannot be plasma-etched. |
| Inter-metal dielectric | none (one level) | PE-TEOS USG dep/etch/dep + CMP (B33) | SOD low-k + SiC seal/etch stop + TEOS cap (C113 to C118) | Lower capacitance (k 4.0 → about 2.7); SiC instead of nitride to keep k low. |
| Planarization | BPSG reflow (local) | CMP of STI, IMD, W (global) | CMP of STI, PMD, W, Cu (global) | DUV depth of focus is only a few hundred nm; many levels need flat surfaces. |
| Pre-metal clean | HF dip | in-situ Ar sputter | Ar for W/Co; H2 plasma for Cu/low-k vias (C154) | Ar resputters Cu onto low-k sidewalls; H2 reduces CuO chemically. |
| Passivation | CVD USG + PECVD nitride (A58, A59) | USG + nitride (B51) | nitride / PSG / nitride + polyimide (C187 to C192) | Cu needs a nitride cap; polyimide buffers package stress and alpha particles. |
| Packaging | wire bonding to Al pads (A60) | wire bonding to Al pads (B53) | C4 flip-chip solder bump on Cr/Cu/Au UBM (C193 to C199) | Area-array I/O, lower inductance, better power delivery. |
| Masks | 7 (+1 pad) | 18 | 23 in this drawing | More metal levels, more implants, more critical layers. |
| Steps (this guide) | 60 | 56 (grouped litho) | 197 (litho split into 4 steps) | Different slide granularity; real flows have hundreds of steps. |

**Three take-aways**
1. Every change in the front end fights one of three things: area (isolation), short-channel effects (LDD, shallow junctions, thin oxide), or resistance (silicide).
2. Every change in the back end fights RC delay and reliability (Cu, low-k, barriers, caps) and is enabled by CMP.
3. Thermal budget falls from flow to flow: drive-ins of hours (A) → RTA of seconds (B) → spike anneals (C), and each new material (silicide, low-k, Cu) sets a new temperature ceiling.
