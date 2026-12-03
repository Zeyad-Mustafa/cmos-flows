# What changed after Flow C

**Step by step:** [Flow D](flow-D-gaa-backside.md) puts most of these changes together in one flow (nanosheets, high-k metal gate, EUV, backside power, Cu pillar bumps), with a figure for every step.

Flow C ends around the 0.13 µm to 90 nm nodes. This page follows each module of Flow C forward to current practice (late 2026). Dates and numbers come from the linked sources (company announcements, conference reports, trade press); they are written in our own words.

| Module in Flow C | What replaced or extended it | First volume use (approx.) |
|---|---|---|
| SiO2/SiON gate + poly gate (C48, C49) | High-k (HfO2-based) dielectric + metal gate | Intel 45 nm, 2007 |
| Unstrained Si channel | Strained Si (SiGe S/D, stress liners) | Intel 90 nm, 2003 |
| Planar transistor on SOI (C1 to C5) | FinFET (tri-gate) | Intel 22 nm, 2011 |
| FinFET | Gate-all-around (GAA) nanosheets | Samsung 3 nm (2022), TSMC N2 and Intel 18A (2025) |
| KrF/ArF lithography (C20, C54) | EUV (13.5 nm), then High-NA EUV | EUV in HVM 2019 (7 nm class) |
| Cu everywhere (C113 to C186) | Co (then Ru, Mo) in the finest local levels and contacts | Intel 10 nm (Co), 2018 |
| Front-side power and signal wiring | Backside power delivery | Intel 18A (PowerVia), 2025 |
| C4 solder bump (C199) | Lead-free SnAg, Cu pillars, micro-bumps, hybrid bonding | Cu pillar mainstream by 2015; hybrid bonding in AMD 3D V-Cache, 2021/22 |

---

## 1. High-k dielectric and metal gate (HKMG)

Flow C's gate oxide is about 2 nm of nitrided SiO2 (C48). Thinner oxide leaks too much by direct tunneling. The fix was to use a material with higher k: it can be physically thicker for the same capacitance. Intel's explanation is that a high-k film can be thicker by roughly the ratio of the dielectric constants without being electrically thicker ([Intel high-k explainer](https://www.intel.com/pressroom/kits/advancedtech/doodle/ref_HiK-MG/high-k.htm)).

- Intel introduced a hafnium-based high-k dielectric with metal gate electrodes at 45 nm. The previous SiO2 gate dielectric at 90 and 65 nm was 1.2 nm thick ([AnandTech, 2007](https://anandtech.com/print/2161)).
- High-volume production began in October 2007 at Fab 32 in Arizona ([Intel press release](https://www.intel.com/pressroom/archive/releases/2007/20071025corp.htm)).
- Why a metal gate as well: poly gates on high-k suffer from Fermi-level pinning and poly depletion. IEEE Spectrum notes that switching to high-k stopped the leak but forced the switch to a metal gate ([IEEE Spectrum](https://spectrum.ieee.org/semiconductors/design/intel-45nanometer-penryn-processors-arrive)).
- Process consequence: the poly gate of C49 to C59 became a sacrificial "dummy" gate in gate-last (replacement metal gate) flows, removed after the S/D anneal and refilled with work-function metals. Atomic layer deposition (ALD) became essential for the dielectric ([Physics Today](https://physicstoday.aip.org/news/semiconductor-industry-switches-to-hafnium-based-transistors)).

## 2. Strain engineering

Flow C's stress-free channel was replaced by deliberately strained silicon. Intel's own timeline lists SiGe strained silicon introduced at 90 nm in 2003, with a second generation at 65 nm ([Intel 22 nm presentation](https://www.intel.com/content/dam/www/public/us/en/documents/presentation/revolutionary-22nm-transistor-technology-presentation.pdf)). Typical techniques: embedded SiGe S/D for PMOS (compressive), tensile nitride liners for NMOS (the CESL of C91 became a stressor), and later SiGe channels.

## 3. FinFET

Planar transistors (Flow C, even on SOI) lose gate control at short gate lengths. A fin lets the gate wrap three sides of the channel.

- Intel announced its 22 nm tri-gate transistor on 4 May 2011, for volume manufacturing by the end of that year; the FinFET concept came from UC Berkeley ([UC Berkeley](https://vcresearch.berkeley.edu/node/19010)).
- Intel reported up to 37 % higher performance at low voltage than its 32 nm planar transistors ([The Register](https://www.theregister.com/2011/05/04/intel_press_conference)).
- The 22 nm tri-gate devices were built on bulk silicon and are fully depleted ([RealWorldTech](https://www.realworldtech.com/?p=1082)). So the FinFET era largely returned to bulk wafers, while FD-SOI continued as a separate planar branch.
- Process consequence: STI (Flow B/C) became fin-reveal recess etch; spacers and S/D formation (epitaxial raised S/D) were reinvented around fins.

## 4. Gate-all-around nanosheets

The next step stacks horizontal silicon sheets and wraps the gate around all four sides of each.

- TSMC states on its 2 nm page that N2, its first-generation nanosheet technology, entered volume production in Q4 2025 ([Tom's Hardware](https://tomshardware.com/tech-industry/semiconductors/tsmc-begins-quietly-volume-production-of-2nm-class-chips-first-gaa-transistor-for-tsmc-claims-up-to-15-percent-improvement-at-iso-power)).
- Versus N3E, TSMC quotes 10 to 15 % more performance at the same power or 25 to 30 % less power at the same performance ([TechSpot](https://www.techspot.com/news/110755-tsmc-2nm-n2-process-officially-enters-volume-production.html)).
- Intel's GAA transistor (RibbonFET) is part of Intel 18A, together with backside power; see section 7 ([Intel 18A](https://www.intel.com/content/www/us/en/foundry/process/18a.html?wapkw=18A)).
- Samsung introduced GAA (MBCFET) at its 3 nm node in 2022.

## 5. EUV lithography

Flow C prints with KrF (248 nm) and ArF (193 nm). Below about 40 nm pitch, ArF needed multiple patterning (SADP, SAQP), which multiplied the lithography and etch loops described in Flow C.

- ASML reports that EUV entered high-volume chip manufacturing at customer sites in 2019, after a 20-year development, using 13.5 nm light ([ASML 2019 annual report](https://www.asml.com/en/investors/annual-report/2019/highlights)).
- The NXE:3400C supports volume production at the 7 and 5 nm nodes ([ASML NXE:3400C](https://www.asml.com/products/euv-lithography-systems/twinscan-nxe3400c)).
- NXE systems have NA = 0.33 and print features down to 13 nm. The High-NA EXE platform is planned for volume manufacturing in 2025 to 2026 ([ASML EUV systems](https://www.asml.com/en/products/euv-lithography-systems)).
- Check the Rayleigh equation from [calculations.md](calculations.md): with λ = 13.5 nm, NA = 0.33, k1 = 0.32, R ≈ 13 nm.

## 6. Interconnect: cobalt, ruthenium, and beyond copper

Flow C's Cu damascene meets a limit at very narrow lines: the barrier takes up a growing share of the cross-section, and electron scattering at surfaces and grain boundaries raises resistivity.

- Intel's 10 nm process (detailed at IEDM 2017) used cobalt for local interconnect, vias, and trench contacts, as well as Co liners. Bulk Co has higher resistivity than Cu, but a Co liner/barrier can be as thin as about 1 nm ([WikiChip Fuse](https://fuse.wikichip.org/news/525/iedm-2017-isscc-2018-intels-10nm-switching-to-cobalt-interconnects/2)).
- Semiconductor Engineering reports that the M0 and M1 layers at Intel 10 nm used Co while the upper layers stayed Cu ([Semiconductor Engineering](https://semiengineering.com/big-changes-in-tiny-interconnects)).
- Ruthenium is the leading next candidate because it needs no barrier. imec has proposed direct metal etch (semi-damascene) for very tight pitches, which brings back subtractive patterning, the method of Flows A and B ([Semiconductor Engineering](https://semiengineering.com/interconnects-approach-tipping-point)).

## 7. Backside power delivery

In Flows B and C, power and signals share the same front-side metal stack. Backside power moves the power network under the transistors, with the wafer thinned from the back.

- Intel's 18A combines RibbonFET GAA transistors with PowerVia backside power ([Intel 18A explained](https://www.intel.com/content/www/us/en/newsroom/news/intel-18a-process-technology-simply-explained.html)).
- Intel's PowerVia test chip achieved over 90 % cell utilization ([Intel newsroom](https://newsroom.intel.com/client-computing/powervia-test-shows-industry-leading-performance)).
- Intel's technology brief describes 18A as the first foundry technology with both GAA and backside power in high-volume manufacturing. It also says backside power relaxes the front-side signal pitch, cutting masks by up to 44 % on two of the lowest routing layers ([Intel 18A technology brief](https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2026-06/foundry-18a-technology-brief.pdf)).
- TSMC's A16 adds its own backside power scheme (Super Power Rail) after N2 ([Tom's Hardware](https://tomshardware.com/tech-industry/tsmcs-2nm-n2-process-node-enters-production-this-year-a16-and-n2p-arriving-next-year)).

## 8. Packaging: from C4 bumps to hybrid bonding

The C4 bump of C199 has been replaced step by step. First came lead-free SnAg and Cu pillars (see C200), then micro-bumps for 2.5D/3D stacking, and now hybrid bonding: direct Cu-to-Cu and oxide-to-oxide bonding without solder.

- AMD's 3D V-Cache stacks 64 MB of SRAM on a CPU chiplet using hybrid bonding ([Tom's Hardware](https://tomshardware.com/news/amd-unveils-more-ryzen-3d-packaging-and-v-cache-details-at-hot-chips)). It uses TSMC's SoIC-X die-to-wafer hybrid bonding ([SemiAnalysis](https://newsletter.semianalysis.com/p/hybrid-bonding-process-flow-advanced)).
- A 2026 roadmap report says TSMC has scaled its SoIC bond pitch from 9 µm to 6 µm and plans 4.5 µm by 2029, and that Intel began shipping Foveros Direct hybrid bonding in its Clearwater Forest server CPU in early 2026 ([Tom's Hardware, 2026](https://www.tomshardware.com/uk/tech-industry/semiconductors/hybrid-bonding-roadmap-examined)).
- Process link to this guide: hybrid bonding is essentially a Cu damascene level (C131 to C135) polished to near-perfect flatness and bonded face to face, so CMP and Cu/dielectric surface control become packaging steps.

## 9. Other changes worth knowing

- **Silicide:** CoSi2 (C89) gave way to NiSi (65 nm and below, lower Si consumption), and then to trench contacts with Ti-based silicides.
- **Anneals:** spike RTA (C86) was followed by millisecond flash and laser annealing.
- **Dielectrics:** spin-on low-k (C114) largely gave way to CVD SiCOH and porous SiCOH, and air gaps appeared in tight-pitch levels.
- **Substrates:** FD-SOI (ultra-thin body and BOX) continued for low-power and RF chips, a direct descendant of the SOI in Flow C.

## How each Flow C step would look today (summary)

| Flow C | Today (leading edge) |
|---|---|
| SIMOX SOI wafer | bulk Si for FinFET/GAA (FD-SOI by Smart Cut in some lines) |
| STI to BOX | fin/nanosheet stack patterning + STI recess (fin reveal) |
| Gate oxide + a-Si gate | dummy poly gate → replacement metal gate with HfO2 high-k (ALD) |
| LDD + spacer + S/D implant | inner spacers, epitaxial SiGe:B / Si:P source/drain |
| CoSi2 | trench contacts, Ti silicide, Co/W/Ru contact fill |
| W contacts + W LI | Co/W/Mo/Ru contacts, contact-over-active-gate |
| Cu/low-k dual damascene, 5 levels | 15+ levels, Cu with Co/Ru caps and liners, Ru or subtractive metals at the tightest pitches, air gaps |
| KrF/ArF single exposure | EUV (single or double patterning), High-NA EUV emerging |
| Front-side power | backside power delivery (PowerVia, Super Power Rail) |
| Pb-Sn C4 bump | SnAg / Cu pillar, micro-bumps, hybrid bonding (SoIC, Foveros Direct) |
