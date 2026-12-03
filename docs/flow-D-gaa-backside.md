# Flow D: Modern GAA nanosheet CMOS with backside power (2020s)

**Era and scale.** The 2 nm class and below (TSMC N2 and A16, Intel 18A, Samsung SF2), 300 mm wafers, extreme-ultraviolet (EUV) lithography on the critical layers. The transistor is a gate-all-around (GAA) nanosheet: a stack of thin horizontal silicon sheets with the gate wrapped around each sheet. Power comes from the back of the wafer: the wafer is bonded face down to a carrier wafer, the original substrate is removed, and contacts and power rails are built on the back, directly under the transistors. Production recipes are confidential, so this page follows the steps published in conference papers and patents; the step list is a representative flow, not the exact flow of any one company.

**What changed since Flow C.** Planar transistor → stacked nanosheets. SOI wafer → bulk wafer with a dielectric layer under the sheets (bottom dielectric isolation, BDI). Poly gate and SiO2 → high-k dielectric and metal gate, made by replacing a dummy gate (gate last). Implanted source/drain → in-situ doped epitaxial source/drain; the device needs almost no ion implantation. Salicide → contact silicide formed only at the bottom of the contact trench. Front-side power wiring → backside power rails. Pb-Sn C4 bump → lead-free Cu pillar with SnAg cap.

**Layout of every figure.** The page is an *X-cut*: a vertical cut along one fin (one nanosheet stack), across the gates. NMOS is on the left and PMOS on the right, drawn side by side in one cut as in Flows A to C; on a real chip they sit on different fins of the same cell. Each device has two active gates that share one drain in the middle; the two outer source/drain regions are sources. Each fin ends under an *edge dummy gate*. The circuit is an inverter: the drains connect upward through the front-side contacts to M0 (the output); the sources connect downward through backside contacts to the backside power rails (VSS for NMOS, VDD for PMOS); the input reaches the NMOS gate through a gate contact on top of the gate (over the active area).

**Directions you cannot see.** Some steps act in the direction normal to the page: the fins are patterned as lines in that direction, and the selective SiGe etches reach the layers between the sheets from the sides of the fin. The text explains these steps; the figure shows their result.

**Scale.** 1 drawing unit = 10 nm, scale bar 50 nm, no vertical exaggeration. Films thinner than about 2 nm (interfacial oxide, liners) are drawn thicker. The upper metal levels, the carrier wafer, the grinding, and the bump are drawn far smaller than reality (a real Cu pillar is tens of µm wide).

**Numbers.** Every number is *typical* and given as a range. Companies publish few process details for 2 nm, so the ranges come from research papers, patents, and the textbooks below; where sources differ, the step says so.

**References used on this page** (cited by short key):

| Key | Reference |
|---|---|
| [Loubet] | N. Loubet et al., "Stacked nanosheet gate-all-around transistor to enable scaling beyond FinFET", VLSI Technology 2017 (IBM, GlobalFoundries, Samsung). |
| [Barraud] | S. Barraud et al., "Vertically stacked-nanowires MOSFETs in a replacement metal gate process with inner spacer and SiGe source/drain", IEDM 2016 ([PDF](https://hal-cea.archives-ouvertes.fr/cea-01973383/file/1-Barraud_IEDM2016.pdf)). |
| [Bao] | R. Bao et al., "A novel dry selective etch of SiGe for the enablement of high performance logic stacked gate-all-around nanosheet devices", VLSI Technology 2020 ([IBM](https://research.ibm.com/publications/a-novel-dry-selective-etch-of-sige-for-the-enablement-of-high-performance-logic-stacked-gate-all-around-nanosheet-devices)). |
| [Yeap] | G. Yeap et al. (TSMC), "2nm platform technology featuring energy-efficient nanosheet transistors and interconnects co-optimized with 3DIC", IEDM 2024 ([TSMC research](https://research.tsmc.com/page/logic/97.html); summary in [IEEE Spectrum](https://spectrum.ieee.org/tsmc-n2)). |
| [IBM2nm] | Analysis of the IBM 2 nm test chip: 5 nm thick sheets, 15 to 70 nm wide, 44 nm gate pitch, 12 nm gate length ([Semiconductor Digest](https://semiconductor-digest.com/?p=14805)). |
| [Intel] | Intel PowerVia papers, VLSI Symposium 2023 ([IEEE Spectrum](https://spectrum.ieee.org/backside-power-delivery-2661088734), [Intel newsroom](https://newsroom.intel.com/client-computing/powervia-intel-achieves-chipmaking-breakthrough)). |
| [BSPDN] | Backside power delivery process challenges: bonding, thinning, overlay ([Semiconductor Engineering](https://semiengineering.com/backside-power-delivery-gears-up-for-2nm-devices)). |
| [Pat] | US patents on nanosheet and backside flows (IBM and others): BDI from a high-Ge SiGe layer ([US 11387319](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11387319), [US 12453170](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12453170)); SiGe etch-stop layer and backside contact placeholder ([US 12604496](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12604496), [US 12527032](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12527032), [US 12720853](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12720853)); bonding, flip, thinning ([US 12527068](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12527068)). |
| [Release] | Channel release by plasma-free dry SiGe etch, *Nanomaterials* 13 (2023) 504 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9920338)). |
| [BDI] | Full bottom dielectric isolation in stacked Si nanosheet GAA transistors, *Micromachines* 14 (2023) 1107 ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10302010/)). |
| [Plummer], [Xiao], [Campbell] | Textbooks for the unit processes; full entries in [flow-A-locos.md](flow-A-locos.md). |

Unit-process background is in [docs/modules](modules/index.md); the masks are listed in [masks.md](masks.md); today's technology overview is in [today.md](today.md).

**Litho steps in this flow.** Each lithography loop is split into "resist coat and exposure" (the figure shows the reticle, the light, and the exposed resist) and "develop". The critical layers use EUV (13.5 nm) with chemically amplified or metal-oxide resists only about 30 to 40 nm thick on top of thin underlayers; the block masks (Masks 4 to 6) use 193 nm immersion (ArF-i) lithography. All masks are drawn as positive resist for consistency with Flows A to C.

---

## Part 1: Substrate and the epitaxial stack (D1 to D5)

### D1: Bare p-type Si wafer (300 mm)
![cross-section](../figures/D/D1.svg)
- **Mask:** none.
- **What happens:** The starting point is a polished, lightly doped p-type (100) bulk silicon wafer. There is no SOI wafer in this flow: the isolation under the transistors (BDI) and the etch-stop for backside thinning are both built by epitaxy in the next steps.
- **Why:** Bulk wafers are cheaper than SOI and are the base of FinFET and nanosheet production. In a backside power flow the substrate is a temporary handle: most of it is ground away in D99 and D100.
- **How (typical):** Czochralski Si, 300 mm diameter, 775 µm thick, about 1 to 20 Ω·cm, notch, epi-ready surface with very low particle and metal levels [Xiao; Plummer].
- **Watch out:** The total thickness variation (TTV) and flatness of the wafer matter more than before, because the wafer is later bonded and thinned to a few hundred nanometres of material.
- **Q&A:**
    1. *Why does a nanosheet flow not need an SOI wafer?* The sheets are isolated from the substrate by the BDI layer formed from a sacrificial high-Ge SiGe layer (D4, D23, D24), and the stop layer for backside thinning is an epitaxial SiGe layer (D3). Both are made by epitaxy on a cheaper bulk wafer.
    2. *What happens to the original substrate in this flow?* It carries the wafer through all front-side processing, then it is removed from the back (grinding, CMP, and selective wet etch) after bonding to a carrier wafer.

### D2: Pre-epitaxy clean and H2 bake
![cross-section](../figures/D/D2.svg)
- **Mask:** none.
- **What happens:** Particles, organics, metals, and the native oxide are removed. In the epitaxy chamber a hydrogen bake removes the last oxide and carbon so that the next layers grow as perfect single crystal.
- **Why:** Every defect at this interface (oxide islands, carbon, particles) seeds stacking faults and dislocations that propagate through the whole Si/SiGe stack and the channels.
- **How (typical):** SC-1 and SC-2 (or ozone-water based cleans), HF last; in-situ H2 bake at about 800 to 900 °C for tens of seconds to a few minutes, or a lower-temperature bake after a plasma pre-clean [Plummer; Xiao].
- **Watch out:** Too hot a bake roughens the surface (Si atoms migrate); too cold leaves oxide and carbon. Queue time between the HF clean and epitaxy must be short.
- **Q&A:**
    1. *Why is the last wet step HF?* HF removes the native oxide and leaves a hydrogen-terminated surface that stays oxide-free for a short time, ready for epitaxy.
    2. *What does the H2 bake remove that the wet clean cannot?* The oxide that regrows during the transfer to the epitaxy tool, and carbon contamination; at high temperature H2 reduces the thin oxide to volatile SiO.

### D3: SiGe etch-stop layer and Si cap epitaxy
![cross-section](../figures/D/D3.svg)
- **Mask:** none.
- **What happens:** A thin SiGe layer is grown, followed by a silicon cap layer. The SiGe is buried for the rest of the front-side processing.
- **Why:** After the wafer is flipped, the substrate must be removed down to exactly this level across the whole 300 mm wafer. Grinding alone cannot stop within nanometres; a selective wet etch that removes Si but stops on SiGe can. The Si cap gives the following layers a pure Si surface to grow on, and later it holds the backside contact placeholders (D32 to D34) [Pat].
- **How (typical):** Reduced-pressure CVD (RPCVD) with SiH2Cl2 or SiH4 and GeH4 at about 550 to 700 °C; SiGe with about 20 to 35 % Ge, about 10 to 30 nm thick (below the critical thickness, so it stays strained and defect-free); Si cap a few tens of nm [Pat]. Some flows use an SOI wafer and stop on the buried oxide instead; Intel's first PowerVia flow thins the substrate until the deep "nano-TSVs" are exposed [Intel].
- **Watch out:** Above the critical thickness the SiGe relaxes by forming misfit dislocations; any dislocation runs up into the channels. Ge must not diffuse much in later hot steps, or the etch-stop edge becomes soft.
- **Q&A:**
    1. *Why is a SiGe layer an etch stop for a Si wet etch?* Alkaline Si etchants such as TMAH slow down strongly in SiGe as the Ge content rises (and in heavily B-doped Si), so the etch front stops when it reaches the SiGe.
    2. *What limits the thickness of a strained SiGe layer on Si?* The critical thickness: above it the stored strain energy is released by misfit dislocations. The higher the Ge content (larger lattice mismatch, up to 4.2 % for pure Ge), the thinner the layer must be.

### D4: High-Ge SiGe epitaxy (future bottom dielectric isolation)
![cross-section](../figures/D/D4.svg)
- **Mask:** none.
- **What happens:** A thin SiGe layer with a high Ge content is grown on the Si cap.
- **Why:** This layer is a placeholder. In D23 it is etched away selectively (the higher the Ge content, the faster it etches) and in D24 the gap is filled with dielectric. The result is the bottom dielectric isolation (BDI): an insulator between the sheets and the substrate that blocks leakage under the bottom sheet and isolates the source/drain from the substrate [Pat; BDI; IBM2nm].
- **How (typical):** About 55 to 60 % Ge, about 8 to 12 nm thick (limited by the critical thickness), grown at lower temperature (below about 500 to 550 °C) to keep the high Ge content [Pat].
- **Watch out:** The thin BDI leaves little margin for the source/drain recess etch in D26; if the recess punches through, the epi touches the substrate again.
- **Q&A:**
    1. *Without BDI, what leakage path exists under a nanosheet transistor?* The silicon below the bottom sheet acts as a parasitic planar channel under the gate, and the source/drain epi touches the substrate, so current can flow from source to drain through the substrate.
    2. *Why must this layer have a different Ge content from the sacrificial layers in D5?* So that it can be removed first (D23) while the ~25 to 30 % Ge layers between the sheets stay in place until the channel release (D53).

### D5: Si/SiGe superlattice epitaxy (three channel sheets)
![cross-section](../figures/D/D5.svg)
- **Mask:** none.
- **What happens:** Alternating layers of SiGe and Si are grown: three pairs, with Si on top. The Si layers become the transistor channels; the SiGe layers are sacrificial and will be replaced by the gate.
- **Why:** In a nanosheet the channel thickness is set by epitaxy (nanometre control) and not by etching, which gives very uniform channels. Stacking sheets multiplies the drive current per footprint. The SiGe thickness sets the vertical space for the gate dielectric and the work-function metal between the sheets.
- **How (typical):** Si sheets about 5 to 7 nm thick; SiGe about 8 to 12 nm with about 25 to 35 % Ge; three sheets is the usual choice (IBM 2 nm, Samsung 3 nm GAA); total stack about 50 to 75 nm. RPCVD at about 550 to 650 °C for sharp interfaces [Loubet; IBM2nm; Pat]. The sheet *width* is not set here; it is set by the fin width (D7), and N2 offers cells with different sheet widths ("NanoFlex") [Yeap].
- **Watch out:** Ge interdiffusion during every later thermal step blurs the interfaces and changes sheet thickness; the total strain in the stack must stay below the relaxation limit; thickness uniformity across the wafer sets threshold-voltage uniformity.
- **Q&A:**
    1. *Why is nanosheet thickness better controlled than FinFET fin width?* Sheet thickness is set by the epitaxy growth rate and time (sub-nanometre control). Fin width is set by lithography and etch, which vary by a few nanometres.
    2. *Each sheet is 30 nm wide and 5 nm thick; what is the effective width of a 3-sheet stack?* Each sheet conducts on its perimeter: 2 × (30 + 5) = 70 nm per sheet, so 3 × 70 = 210 nm per stack.
    3. *Why not grow 6 sheets for more current?* Taller stacks are harder to etch vertically and fill, the lower sheets get more resistance from the source/drain path, and the gate and parasitic capacitance grow. The gain per added sheet shrinks.

---

## Part 2: Fin patterning and STI (D6 to D15)

### D6: Pad oxide and SiN hard mask
![cross-section](../figures/D/D6.svg)
- **Mask:** none.
- **What happens:** A thin oxide and a SiN layer are deposited over the stack.
- **Why:** The SiN is the hard mask for the deep fin etch (resist alone is too thin) and the stop layer for STI CMP (D13). The pad oxide protects the top Si sheet and relieves stress from the nitride.
- **How (typical):** Pad oxide about 2 to 5 nm (ALD or low-temperature oxide, to save thermal budget); SiN about 20 to 40 nm by LPCVD or PECVD. For SAQP the mandrel and spacer films (a-Si, SiO2, a-C) sit on top of this stack [Xiao; Loubet].
- **Watch out:** A thermal oxidation would oxidize SiGe faster than Si and pile Ge up at the interface; low-temperature deposition is preferred.
- **Q&A:**
    1. *Why is SiN a good CMP stop for oxide CMP?* Ceria-based oxide slurries remove SiO2 many times faster than SiN, so polishing slows down sharply when the nitride is exposed.
    2. *Why not grow the pad oxide by thermal oxidation as in Flows A to C?* The top of the stack contains SiGe a few nanometres below the surface; thermal oxidation at 900 °C or more would cause Ge interdiffusion and Ge pile-up.

### D7: Mask 1 (fin and active): resist coat and exposure
![cross-section](../figures/D/D7.svg)
- **Mask:** Mask 1, clear field.
- **What happens:** Resist is coated and exposed. Along this cut the resist stays on the two fin regions (NMOS and PMOS) and is exposed over the regions that become STI.
- **Why:** The fins themselves are long lines in the direction normal to this page. They are printed by self-aligned quadruple patterning (SAQP: mandrel, spacer, mandrel pull, second spacer) or by EUV with SADP, and then a "fin cut" or active mask removes the unwanted fin segments. In this cut we see only the result: where the fin starts and ends.
- **How (typical):** SAQP from 193 nm immersion lithography, or EUV (13.5 nm, NA 0.33) for the cut masks; EUV resist about 30 to 40 nm on thin underlayers; dose about 30 to 70 mJ/cm² [Xiao]. Nanosheet stacks can be wider than FinFET fins (about 15 to 70 nm), and N2 offers several sheet widths [IBM2nm; Yeap].
- **Watch out:** Line-edge roughness of the fin becomes sheet-width variation; stochastic EUV defects (missing or bridging features) at low dose.
- **Q&A:**
    1. *A 193 nm immersion scanner prints about 76 to 80 nm pitch in one exposure. What final pitch does SAQP give?* One quarter of the mandrel pitch: about 19 to 20 nm.
    2. *Why is the fin pattern not visible in this cut?* The cut runs along one fin. The fins are parallel lines normal to the page; their pitch would only be visible in a cut across the fins (the Y-cut).

### D8: Develop
![cross-section](../figures/D/D8.svg)
- **Mask:** none (pattern from Mask 1).
- **What happens:** The exposed resist dissolves; resist remains over the fin regions.
- **Why:** The resist pattern is the etch mask for the hard mask and the stack.
- **How (typical):** Post-exposure bake (PEB) for chemically amplified resist, then 2.38 % TMAH; CD-SEM and overlay measurement [Xiao].
- **Watch out:** Pattern collapse of thin, high lines during drying; resist scumming in narrow spaces.
- **Q&A:**
    1. *What does the PEB do in a chemically amplified resist?* The acid generated by the light diffuses and catalyses the deprotection reaction, so one photon causes many reactions (amplification). Its temperature and time set the CD.
    2. *Why is overlay measured after develop and before etch?* If the overlay is out of spec the resist can still be stripped and the litho step reworked; after etch the error is permanent.

### D9: Fin etch: hard mask, stack, and substrate
![cross-section](../figures/D/D9.svg)
- **Mask:** none (resist from Mask 1).
- **What happens:** An anisotropic plasma etch cuts through the SiN, the pad oxide, the Si/SiGe stack, the high-Ge SiGe, the Si cap, the etch-stop layer, and into the substrate.
- **Why:** This defines the active stacks and the trenches for STI. The trench goes deeper than the etch-stop layer so that the STI later separates neighbouring devices also after the backside thinning.
- **How (typical):** Fluorocarbon chemistry for SiN and oxide; HBr/Cl2/O2 based chemistry for Si and SiGe with similar etch rates for both, to keep a vertical, smooth sidewall; trench depth below the stack about 30 to 100 nm [Loubet; Plummer].
- **Watch out:** SiGe often etches faster than Si laterally (notched sidewall); a tapered profile makes the lower sheets wider than the upper ones; aspect-ratio dependent etching between dense and isolated fins.
- **Q&A:**
    1. *Why must Si and SiGe etch at nearly the same rate here?* Otherwise the stack sidewall becomes scalloped, and the sheets get different widths from the SiGe recess. Later lateral etches (D23, D27, D53) start from this sidewall, so its shape propagates.
    2. *The fin sidewall angle is 88°; the stack is 60 nm tall. How much wider is the bottom sheet than the top sheet?* Each side moves 60 × tan(2°) ≈ 2.1 nm; both sides: about 4 nm wider.

### D10: Strip resist and clean
![cross-section](../figures/D/D10.svg)
- **Mask:** none.
- **What happens:** The remaining resist and etch polymers are removed.
- **Why:** Residues would contaminate the STI liner and fill.
- **How (typical):** O2 or N2/H2 plasma ash, then a wet clean chosen to be gentle on SiGe [Xiao].
- **Watch out:** SC-1 (NH4OH/H2O2) and many oxidizing cleans etch SiGe faster than Si: the exposed SiGe edges on the fin sidewall can recess before the inner-spacer step that is supposed to define this recess.
- **Q&A:**
    1. *Why is the clean chemistry more restricted in a nanosheet flow than in Flow C?* The fin sidewalls expose SiGe, which many standard cleans etch or oxidize, changing the later inner-spacer and channel-release geometry.
    2. *Why is plasma ashing done before the wet clean?* The ash converts the bulk of the resist to CO2 and H2O quickly; the wet step then only removes residues and particles.

### D11: STI liner
![cross-section](../figures/D/D11.svg)
- **Mask:** none.
- **What happens:** A thin oxide liner (sometimes with a thin SiN liner) covers the trench walls and the fin sides.
- **Why:** The liner repairs etch damage, gives a clean interface to the STI fill, and protects the stack sidewall during the fill anneal.
- **How (typical):** About 2 to 4 nm by ALD or low-temperature oxidation (radical oxidation); a SiN liner of a few nm can be added as an oxidation barrier [Plummer; Xiao].
- **Watch out:** High-temperature thermal oxidation (as in Flows B and C) is avoided: it oxidizes SiGe preferentially and drives Ge interdiffusion.
- **Q&A:**
    1. *Why can a SiN liner help during the STI fill anneal?* The steam anneal of the flowable oxide (D12) would otherwise oxidize the fin sidewalls and consume part of the sheets; SiN blocks oxygen diffusion.
    2. *What is radical (plasma or ISSG) oxidation and why is it used here?* Oxidation by atomic oxygen at lower temperature with nearly equal rates on different materials and orientations; it gives a thin, uniform liner with less thermal budget.

### D12: STI fill (flowable CVD oxide) and anneal
![cross-section](../figures/D/D12.svg)
- **Mask:** none.
- **What happens:** The trenches are overfilled with oxide.
- **Why:** The STI oxide isolates neighbouring devices and later forms part of the backside surface.
- **How (typical):** Flowable CVD (FCVD): a liquid-like Si-N-H film flows into narrow trenches without voids, then an ozone cure and steam anneal at about 400 to 700 °C convert it to SiO2; a higher-temperature dry anneal densifies it if the stack allows [Xiao]. HDP-CVD (used in Flows B and C) cannot fill trenches this narrow without voids.
- **Watch out:** Film shrinkage stresses the fins (fin bending); poor densification makes the oxide etch fast in later cleans; the steam anneal must not oxidize the stack.
- **Q&A:**
    1. *Why did the industry move from HDP-CVD to flowable CVD for STI?* HDP-CVD deposits and sputters at the same time; at aspect ratios above about 6 to 8 it pinches off and leaves voids. Flowable films fill like a liquid.
    2. *Why is the anneal temperature limited in this flow?* Ge diffuses between SiGe and Si layers at high temperature, blurring the sheets and changing their thickness.

### D13: STI CMP, stop on SiN
![cross-section](../figures/D/D13.svg)
- **Mask:** none.
- **What happens:** The oxide overburden is polished off; polishing stops on the SiN hard mask.
- **Why:** Gives a flat surface with oxide only in the trenches.
- **How (typical):** Ceria slurry with high oxide:nitride selectivity (about 20 to 50); dummy fill patterns keep the pattern density uniform [Xiao].
- **Watch out:** Dishing in wide trenches; SiN erosion in dense regions; scratches.
- **Q&A:**
    1. *Why are dummy features added in empty regions of the layout?* CMP removal depends on local pattern density; dummy features make the density uniform so that polishing ends at the same height everywhere.
    2. *What is the difference between dishing and erosion?* Dishing is the recess of a wide soft region (oxide in a wide trench); erosion is the thinning of a whole dense array including the hard material (SiN).

### D14: STI recess (fin reveal)
![cross-section](../figures/D/D14.svg)
- **Mask:** none.
- **What happens:** The STI oxide is recessed so that the stack stands above it. The STI top ends near the bottom of the stack, at the high-Ge SiGe layer.
- **Why:** The gate must wrap around the sheets from the sides (in the Y direction), so the sides of the stack must be free. The high-Ge layer must also be open at the fin sides so that it can be etched out laterally in D23.
- **How (typical):** Dry, self-limiting oxide removal (NH3/NF3 remote plasma forming a salt that is sublimed, or HF/NH3 chemical oxide removal) for good depth control; dilute HF is also used [Xiao].
- **Watch out:** The recess depth must be uniform: too shallow leaves the bottom sheet partly buried; too deep exposes the Si below the stack, where the gate could form a parasitic channel if BDI fails.
- **Q&A:**
    1. *Why is a dry, self-limiting recess preferred to dilute HF?* Each cycle removes a fixed thickness and the process is less sensitive to pattern density and to the local oxide quality, so the fin reveal is uniform.
    2. *Where should the STI top end in a nanosheet flow, and why?* Near the bottom of the stack (at the high-Ge layer): the sheets must be fully exposed, but the silicon below should stay covered.

### D15: Strip SiN hard mask and pad oxide
![cross-section](../figures/D/D15.svg)
- **Mask:** none.
- **What happens:** The SiN hard mask and the pad oxide are removed; the top sheet is exposed.
- **Why:** The dummy gate stack is built directly on the fin.
- **How (typical):** Hot phosphoric acid (about 150 to 165 °C) for SiN, selective to oxide; then a short dilute HF dip for the pad oxide [Xiao; Plummer].
- **Watch out:** The HF dip also recesses the STI slightly; the top Si sheet must not be roughened.
- **Q&A:**
    1. *Why is hot phosphoric acid used for SiN?* It etches Si3N4 tens of times faster than SiO2 and barely attacks Si.
    2. *The HF dip removes 3 nm of pad oxide plus 20 % over-etch. How much does the STI recess?* About 3.6 nm, if the STI oxide etches at the same rate as the pad oxide (in practice a little more, as FCVD oxide is less dense).

---

## Part 3: Dummy gate (D16 to D22)

### D16: Dummy gate oxide (ALD)
![cross-section](../figures/D/D16.svg)
- **Mask:** none.
- **What happens:** A thin oxide covers the fin and the STI.
- **Why:** It protects the sheets during the dummy-gate etch (D22) and is the etch stop for that etch. In many flows the same oxide stays as the thick gate oxide of the I/O transistors.
- **How (typical):** About 2 to 3 nm by ALD or low-temperature radical oxidation [Loubet; Pat].
- **Watch out:** Must be uniform on the fin top and sidewalls (normal to the page), since the a-Si etch over-etches along the full fin height.
- **Q&A:**
    1. *Why is it called a dummy oxide?* It is removed again in D52 before the real gate dielectric is deposited; it only serves the dummy gate.
    2. *Why is the dummy gate oxide not the real gate dielectric?* The real dielectric (IL + HfO2) must not see the high temperatures of the source/drain steps; in a gate-last flow it is deposited after them.

### D17: Amorphous Si deposition and CMP
![cross-section](../figures/D/D17.svg)
- **Mask:** none.
- **What happens:** Amorphous silicon fills over the fins and is polished flat.
- **Why:** The a-Si forms the dummy gates, which hold the place of the real gate during all hot steps. The CMP gives a flat surface for the gate lithography.
- **How (typical):** LPCVD a-Si at about 500 to 550 °C; total height after CMP about 60 to 100 nm above the fin top [Loubet; Xiao].
- **Watch out:** a-Si thickness non-uniformity becomes gate-height variation; crystallization in later hot steps can roughen the gate sidewalls.
- **Q&A:**
    1. *Why a-Si and not polysilicon for the dummy gate?* a-Si deposited at lower temperature is smoother and has no grains, which gives straighter gate sidewalls after etch.
    2. *Why polish the a-Si before the gate lithography?* The fins create topography; a flat surface keeps the focus and the etch depth uniform for the gate lines.

### D18: Gate hard mask deposition (SiN/SiO2)
![cross-section](../figures/D/D18.svg)
- **Mask:** none.
- **What happens:** A SiN plus SiO2 hard mask covers the a-Si.
- **Why:** The thin EUV resist cannot survive the tall a-Si etch; the pattern is first transferred into this hard mask. The hard mask also protects the gate top during spacer and recess etches.
- **How (typical):** PECVD or LPCVD SiN about 20 to 40 nm plus oxide about 20 to 40 nm [Xiao].
- **Watch out:** Hard mask erosion during the long sequence of spacer and recess etches; if it opens, the a-Si top gets etched or grows epi.
- **Q&A:**
    1. *Name two jobs of the gate hard mask after the gate etch.* It protects the dummy gate top from the spacer etch-back and source/drain recess etch, and it prevents epitaxial growth on the a-Si.
    2. *Why two layers (SiN and SiO2)?* Each layer is the etch stop of the other, which gives more control: the oxide survives Si etches, the nitride survives oxide etches.

### D19: Mask 2 (dummy gate): resist coat and EUV exposure
![cross-section](../figures/D/D19.svg)
- **Mask:** Mask 2, clear field.
- **What happens:** Resist lines are printed where the gates will be: two active gates per device and an edge dummy gate at each fin end.
- **Why:** Defines gate length and gate pitch (the contacted gate pitch, CPP), the most critical dimension of the chip.
- **How (typical):** CPP about 45 to 50 nm, gate length about 12 to 16 nm [IBM2nm]; printed with EUV or with SADP from 193 nm immersion; gate lines continue across many fins (normal to the page) and are later separated by a gate-cut mask (not visible in this cut).
- **Watch out:** Gate CD uniformity directly sets threshold-voltage and speed variation; line-edge roughness.
- **Q&A:**
    1. *Why does every fin end sit under a dummy gate?* The source/drain cavity then has gate spacers on both sides, so the epi grows in a closed cavity and the end device behaves like the inner ones. A fin ending in an open cavity gives a poorly shaped epi.
    2. *What is the contacted gate pitch (CPP)?* The repeat distance of the gate lines, including the gate, two spacers, and the source/drain contact between them. With M0 pitch it sets the standard-cell area.

### D20: Develop
![cross-section](../figures/D/D20.svg)
- **Mask:** none (pattern from Mask 2).
- **What happens:** Resist remains as narrow lines on the hard mask.
- **Why:** Etch mask for the gate hard mask.
- **How (typical):** PEB and TMAH development; CD-SEM on the gate lines [Xiao].
- **Watch out:** Resist line collapse; EUV stochastic line breaks.
- **Q&A:**
    1. *Why are EUV resists so thin?* EUV light is absorbed strongly in the resist, and thin resist also avoids pattern collapse of narrow lines; the price is less etch resistance, so hard masks carry the pattern.
    2. *What is a stochastic defect in EUV?* Few photons per feature at practical doses: random variation in absorbed photons and acid causes rare missing or merged features.

### D21: Etch gate hard mask, strip resist
![cross-section](../figures/D/D21.svg)
- **Mask:** none (resist from Mask 2).
- **What happens:** The oxide and SiN hard mask are etched; the resist is stripped.
- **Why:** The patterned hard mask is now the mask for the a-Si etch.
- **How (typical):** Fluorocarbon plasma (CF4, CHF3, CH2F2 with O2/Ar), stopping on a-Si; ash [Xiao].
- **Watch out:** CD bias (lines grow or shrink in the etch); resist must last through the hard-mask etch.
- **Q&A:**
    1. *Why is resist stripped before the a-Si etch rather than after?* Resist residues in the tall a-Si etch would change the profile and add polymer; the hard mask alone gives cleaner, more vertical gates.
    2. *What is CD bias?* The difference between the developed resist width and the etched feature width.

### D22: Dummy gate etch (a-Si), stop on dummy oxide
![cross-section](../figures/D/D22.svg)
- **Mask:** none (hard mask from Mask 2).
- **What happens:** The a-Si is etched vertically; the etch stops on the dummy oxide on the fin and on the STI.
- **Why:** Forms the dummy gates. Between the gates the fin is free for the spacers and the source/drain.
- **How (typical):** HBr/Cl2/O2 plasma with high a-Si:SiO2 selectivity (above about 100); a long over-etch clears the a-Si along the full fin sidewall (normal to the page) [Xiao; Loubet].
- **Watch out:** a-Si residues ("stringers") at the foot of the fin cause gate-to-epi shorts; footing changes the gate length near the bottom sheets.
- **Q&A:**
    1. *Why is the over-etch long here?* The a-Si is much thicker along the fin sides (fin height plus gate height) than on top of the fin; the etch must clear all of it without punching the 2 nm dummy oxide.
    2. *Over-etch removes the equivalent of 60 nm of a-Si with selectivity 150. How much dummy oxide is lost?* 60 / 150 = 0.4 nm.

---

## Part 4: Bottom isolation, spacers, and source/drain cavities (D23 to D29)

### D23: Selective removal of the high-Ge SiGe layer
![cross-section](../figures/D/D23.svg)
- **Mask:** none.
- **What happens:** The high-Ge SiGe layer under the stack is etched away. The etch reaches it from the fin sides (normal to the page). Afterwards the stack hangs above the Si cap, held by the dummy gates that wrap over it.
- **Why:** Opens the gap that becomes the bottom dielectric isolation (BDI) in the next step [Pat; IBM2nm].
- **How (typical):** Dry, highly selective etch (vapour HCl, or a remote-plasma or plasma-free fluorine-based etch) that removes ~55 to 60 % Ge SiGe much faster than ~25 to 30 % Ge SiGe and Si; lateral etch length about half the sheet width from each side [Pat; Bao; BDI].
- **Watch out:** Selectivity to the sacrificial SiGe above: any attack on it changes the later inner-spacer and gate geometry; the suspended stack must not bend or stick down onto the substrate.
- **Q&A:**
    1. *Why does the stack not fall down when the layer under it is removed?* It is anchored by the dummy gates, which wrap over the top and both sides of the fin and stand on the STI.
    2. *Why does SiGe with more Ge etch faster in these chemistries?* The etch reaction (for example with HCl or fluorine radicals) proceeds much more easily at Ge sites; the rate rises steeply with Ge content, giving selectivity between 60 % and 25 % Ge layers.

### D24: Spacer and BDI deposition (low-k, ALD)
![cross-section](../figures/D/D24.svg)
- **Mask:** none.
- **What happens:** A conformal low-k dielectric covers everything. It forms the gate spacers on the dummy gate sides and, at the same time, fills the gap under the stack, which becomes the BDI.
- **Why:** The spacer separates the gate from the later source/drain contact and sets the distance between the gate and the epi. Filling the BDI gap in the same deposition saves steps.
- **How (typical):** ALD SiOCN, SiBCN, or SiCO (k about 4 to 5, lower than SiN at about 7), about 5 to 8 nm thick; a film thicker than half the gap pinches it off completely [Pat; Loubet].
- **Watch out:** Voids in the BDI if the film pinches off at the gap entrance before the middle is filled; the low-k spacer must survive the later etches and cleans.
- **Q&A:**
    1. *The BDI gap is 10 nm. What minimum conformal thickness fills it?* 5 nm: the film grows from the top and bottom surfaces and meets in the middle.
    2. *Why use a low-k spacer instead of SiN?* The gate-to-contact capacitance is a large part of the total capacitance at 45 nm pitch; lowering k from about 7 to about 4.5 cuts that capacitance by about one third.

### D25: Spacer etch-back
![cross-section](../figures/D/D25.svg)
- **Mask:** none.
- **What happens:** An anisotropic etch removes the spacer film from horizontal surfaces and removes the dummy oxide over the source/drain regions. Spacers remain on the dummy gate sides; the BDI under the stack is shielded and stays.
- **Why:** Opens the fin between the gates for the source/drain recess.
- **How (typical):** Fluorocarbon plasma (for example CH3F/O2 or CF4/CHF3/Ar), stopping on Si; the spacer on the fin sidewalls (normal to the page) is removed by over-etch or is kept as a short fin spacer that confines the epi [Xiao; Loubet].
- **Watch out:** Spacer thinning at the gate top corner (later gate-to-contact short); Si loss on the top sheet.
- **Q&A:**
    1. *Why does a blanket anisotropic etch leave spacers on vertical walls?* The film on a sidewall is thick in the vertical direction (as tall as the wall); the etch removes only the film thickness measured vertically, which clears flat areas first.
    2. *Why is the BDI not etched?* It lies under the stack; the anisotropic etch only removes material that the ions can see from above.

### D26: Source/drain recess etch
![cross-section](../figures/D/D26.svg)
- **Mask:** none (gates and spacers act as the mask).
- **What happens:** The stack is etched between the spacers down to the BDI. The cut exposes the ends of all Si sheets and all SiGe layers on the cavity walls.
- **Why:** The source/drain will be grown in these cavities from the exposed sheet ends, so every sheet connects to the source and drain.
- **How (typical):** Anisotropic HBr/Cl2 or fluorine-based plasma with vertical walls, stopping on the BDI dielectric [Loubet; Pat].
- **Watch out:** A tapered cavity gives different sheet lengths (top vs bottom); punching through the thin BDI; damage to the sheet ends hurts epi quality.
- **Q&A:**
    1. *Why must the cavity walls be vertical?* The cavity wall is the end of every sheet. With a taper, the lower sheets would be longer than the upper ones, giving each sheet a different gate length after the inner spacers.
    2. *What would happen if the recess etched through the BDI?* The epi would grow from the Si cap below as well and touch the substrate, re-opening the leakage path that BDI was supposed to block.

### D27: Lateral SiGe indent (for inner spacers)
![cross-section](../figures/D/D27.svg)
- **Mask:** none.
- **What happens:** A selective isotropic etch recesses the SiGe layers sideways from the cavity walls, a few nanometres under the gate spacers. The Si sheets are barely etched.
- **Why:** The recesses will be filled with dielectric (inner spacers). Without them, the gate metal that later replaces the SiGe would touch the source/drain epi directly.
- **How (typical):** Dry selective SiGe etch with selectivity above about 100 to Si (IBM reports about 150 for SiGe with 25 % Ge); indent depth about equal to the gate spacer thickness, about 5 to 8 nm [Bao; Barraud].
- **Watch out:** The indent depth must be uniform for all sheets and widths (it sets the gate length); the indent shape is often curved ("D-shaped"), which leaves a thin tip of gate near the epi.
- **Q&A:**
    1. *Why should the indent depth match the gate spacer thickness?* Then the inner spacer is aligned with the outer spacer, and the gate length is the same between the sheets as on top of the top sheet.
    2. *Selectivity is 150; the indent is 6 nm. How much Si is lost from each sheet surface?* 6 / 150 = 0.04 nm: negligible.

### D28: Inner spacer deposition (SiN, ALD)
![cross-section](../figures/D/D28.svg)
- **Mask:** none.
- **What happens:** A conformal dielectric fills the indents and covers all surfaces.
- **Why:** The indents must be completely filled to become solid inner spacers.
- **How (typical):** ALD SiN or SiOCN, thicker than half the SiGe layer thickness so the indents pinch off (about 5 to 6 nm for 9 to 10 nm SiGe) [Barraud; Pat].
- **Watch out:** Seams or voids inside the indent; the film must be conformal down the full cavity depth.
- **Q&A:**
    1. *Why is ALD used here and not CVD?* Only ALD, with self-limiting surface reactions, gives the same thickness inside a 9 nm high, 6 nm deep indent at the bottom of a deep cavity as on top.
    2. *What two jobs do inner spacers do?* They isolate the gate between the sheets from the source/drain epi (lower capacitance, no shorts), and they protect the epi when the SiGe is etched out in the channel release (D53).

### D29: Inner spacer etch-back
![cross-section](../figures/D/D29.svg)
- **Mask:** none.
- **What happens:** An isotropic etch removes the inner-spacer film from the cavity walls and floor; the film stays only inside the indents.
- **Why:** The ends of the Si sheets must be clean and bare for epitaxy.
- **How (typical):** Isotropic dry etch or wet etch (for SiN, hot phosphoric acid or a selective dry process) timed to remove about the deposited thickness [Pat; Barraud].
- **Watch out:** Under-etch leaves dielectric on the sheet ends (epi does not grow, open sheet); over-etch recesses the inner spacers and exposes the SiGe again.
- **Q&A:**
    1. *Why must this etch be isotropic?* The film to remove sits on vertical walls (the sheet ends); an anisotropic etch would remove only the floor and leave the wall film.
    2. *Why does the film inside the indents survive an isotropic etch?* The etch removes about the film thickness measured from the open surface; the film inside the indents lies deeper than that.

---

## Part 5: Backside contact placeholder (D30 to D34)

**Why a placeholder?** Backside power needs a contact from the back of the wafer to the source epi. The back is only reachable after bonding and thinning, at the end of the flow, and backside lithography has worse overlay than front-side lithography [Pat]. A placeholder made now, aligned to the gates, marks the contact position: later, from the back, it is removed selectively and the hole lands on the source automatically. This is one published route; TSMC's A16 "Super Power Rail" also contacts the source directly from the back, but its process details are not public [Pat; Yeap].

### D30: Mask 3 (backside contact placeholder): resist coat and exposure
![cross-section](../figures/D/D30.svg)
- **Mask:** Mask 3, dark field: openings under each source.
- **What happens:** Resist fills the cavities and is exposed over the sources only.
- **Why:** Only the sources connect to the power rails on the back; the drains connect upward to the signal wiring.
- **How (typical):** 193 nm immersion or EUV; openings narrower than the cavity, centred between the spacers [Pat].
- **Watch out:** Overlay to the gates: an opening shifted onto the inner spacers narrows the placeholder.
- **Q&A:**
    1. *Why do only the sources get placeholders?* In this inverter the sources carry VSS and VDD (power, now delivered from the back) while the drains carry the output signal (wired on the front).
    2. *Why print the placeholder now rather than the contact later from the back?* Now it is aligned to the gates with front-side overlay accuracy; backside lithography after bonding suffers from wafer distortion.

### D31: Develop
![cross-section](../figures/D/D31.svg)
- **Mask:** none (pattern from Mask 3).
- **What happens:** Openings appear in the resist at the bottom of the source cavities.
- **Why:** Etch mask for the placeholder trench.
- **How (typical):** PEB, TMAH; CD-SEM and overlay check [Xiao].
- **Watch out:** Resist scum at the bottom of deep cavities.
- **Q&A:**
    1. *Why is scum a bigger risk in a cavity than on a flat surface?* The developer exchanges poorly at the bottom of a narrow cavity, and the dose at the bottom of thick resist is lower.
    2. *What is the resist thickness the light must expose here?* The resist above the cavity floor: the planar thickness plus the cavity depth, so the dose must be set for the deepest point.

### D32: Placeholder trench etch through BDI and Si cap
![cross-section](../figures/D/D32.svg)
- **Mask:** none (resist from Mask 3).
- **What happens:** A narrow trench is etched through the BDI and the Si cap, stopping on the SiGe etch-stop layer.
- **Why:** The placeholder must reach the level that will be exposed first from the back after thinning.
- **How (typical):** Fluorocarbon etch for the dielectric BDI, then HBr/Cl2 for Si, stopping on SiGe (endpoint by optical emission) [Pat].
- **Watch out:** Damage of the inner spacers and spacers at the trench edges; depth control at the SiGe stop.
- **Q&A:**
    1. *Why does the trench stop on the etch-stop layer and not go deeper?* After thinning (D100) the back surface is the etch-stop layer level; the placeholder must start just there to be exposed later without extra etching.
    2. *Why two etch chemistries?* The BDI is a dielectric (fluorocarbon etch) and the Si cap is silicon (halogen etch); each chemistry is selective to the other material.

### D33: Strip resist and clean
![cross-section](../figures/D/D33.svg)
- **Mask:** none.
- **What happens:** Resist and polymers are removed; the cavities and trenches are cleaned for epitaxy.
- **Why:** The next step is epitaxy; any residue blocks growth.
- **How (typical):** Plasma ash (N2/H2 preferred over O2 to avoid oxidizing SiGe), then a mild wet clean and an in-situ pre-epi clean [Xiao].
- **Watch out:** Oxidation of the exposed SiGe edges and sheet ends; organics in narrow trenches.
- **Q&A:**
    1. *Why is an O2 ash a problem at this stage?* Oxygen plasma oxidizes the exposed sheet ends and SiGe surfaces; the oxide must then be removed again before epitaxy, which recesses the sheets.
    2. *What surface must be perfectly clean for D34?* The Si at the trench bottom and sides, where the placeholder epi nucleates.

### D34: SiGe placeholder epitaxy
![cross-section](../figures/D/D34.svg)
- **Mask:** none.
- **What happens:** SiGe grows from the bottom of each trench and fills it up to the BDI level.
- **Why:** Holds the place of the future backside contact. SiGe is chosen because it can later be etched away selectively to Si, oxide, and nitride.
- **How (typical):** Selective SiGe epitaxy (bottom-up) with HCl for selectivity at about 550 to 650 °C; Ge content chosen to differ from the PMOS source epi for etch selectivity [Pat].
- **Watch out:** The placeholder must survive all later steps, including hot ones, and stay etchable; in PMOS the source epi above is also SiGe, so the placeholder removal (D105) needs a selectivity contrast (different Ge content, B doping, or a thin interlayer) [Pat].
- **Q&A:**
    1. *Why does the placeholder not grow on the BDI or spacers?* Selective epitaxy nucleates only on crystalline Si or SiGe; with HCl in the gas any nuclei on dielectrics are etched away.
    2. *Why is the PMOS source a special difficulty for the placeholder method?* Both the placeholder and the p+ source epi are SiGe; the etch that removes the placeholder must stop on the epi, so their compositions or doping must differ enough.

---

## Part 6: Source/drain epitaxy (D35 to D47)

### D35: Epi-block liner deposition (SiN)
![cross-section](../figures/D/D35.svg)
- **Mask:** none.
- **What happens:** A thin SiN liner covers the whole wafer, including the cavities.
- **Why:** NMOS and PMOS need different epi (Si:P and SiGe:B). Resist cannot stay on the wafer at epitaxy temperature, so a dielectric liner masks the side that must not grow.
- **How (typical):** ALD or low-temperature CVD SiN, about 3 to 5 nm [Loubet].
- **Watch out:** Pinholes in the liner allow unwanted nodules of epi on the blocked side.
- **Q&A:**
    1. *Why can resist not be used to block epitaxy?* Epitaxy runs at 550 to 700 °C with H2 and HCl; resist would decompose and contaminate the chamber.
    2. *What is a "selective" epitaxy and why does a dielectric block it?* Growth happens only on exposed crystalline semiconductor; on dielectrics no crystal forms, and HCl etches away any nuclei.

### D36: Mask 4 (NMOS S/D open): resist coat and exposure
![cross-section](../figures/D/D36.svg)
- **Mask:** Mask 4, dark field: opening over the NMOS half.
- **What happens:** Resist is exposed over the NMOS devices; the PMOS side stays covered.
- **Why:** The liner is removed only from NMOS so that the n-type epi grows there.
- **How (typical):** 193 nm immersion lithography; the block edge lies over STI between NMOS and PMOS [Xiao].
- **Watch out:** Overlay of the block edge; resist must fill the cavities.
- **Q&A:**
    1. *Why can this mask use a cheaper lithography than the gate mask?* The edge only has to land on the wide STI between NMOS and PMOS; the tolerance is tens of nanometres.
    2. *Where does the edge between NMOS and PMOS sit in a real cell?* Between the n-type and p-type fins of the cell, on the STI.

### D37: Develop
![cross-section](../figures/D/D37.svg)
- **Mask:** none (pattern from Mask 4).
- **What happens:** The NMOS side opens; resist covers the PMOS side.
- **Why:** Etch mask for the liner.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Residual resist in NMOS cavities.
- **Q&A:**
    1. *What happens if resist remains in one NMOS cavity?* The liner stays there and no epi grows: that source or drain is open and the transistor fails.
    2. *Which feature of this cut sets the minimum resist thickness?* The tall dummy gates with their hard mask: the resist must cover them on the PMOS side.

### D38: Etch liner in the NMOS area, strip resist
![cross-section](../figures/D/D38.svg)
- **Mask:** none (resist from Mask 4).
- **What happens:** The SiN liner is removed from the NMOS side; the resist is stripped.
- **Why:** Exposes the NMOS sheet ends for epitaxy.
- **How (typical):** Isotropic dry etch or dilute wet etch of SiN; then N2/H2 ash and clean [Loubet; Xiao].
- **Watch out:** The liner etch must not attack the inner spacers (also SiN in this flow): a short, timed etch is used, or the inner spacer is a different dielectric.
- **Q&A:**
    1. *Why is the liner etch isotropic?* The liner covers the vertical cavity walls (the sheet ends); an anisotropic etch would leave it there.
    2. *Why does the liner etch threaten the inner spacers?* Both can be SiN; a long etch removes inner-spacer material as well.

### D39: NMOS S/D epitaxy (Si:P)
![cross-section](../figures/D/D39.svg)
- **Mask:** none (SiN liner blocks PMOS).
- **What happens:** Phosphorus-doped Si grows from the exposed sheet ends in each NMOS cavity and from the placeholder top; the growth fronts merge and fill the cavity above the top sheet.
- **Why:** Forms the n+ source and drain with very high, active doping and no implant damage. Because the BDI below is dielectric, growth starts only from the sheets (and the placeholder), not from the substrate.
- **How (typical):** Si:P with P about 1 to 5×10²¹ cm⁻³ (sometimes with a lower-doped first layer near the channel), cyclic deposition and etch (with HCl) at about 600 to 700 °C [Loubet; Plummer].
- **Watch out:** Voids where the growth fronts from the sheets merge; faceting; P diffusing into the channel during later anneals.
- **Q&A:**
    1. *Why is in-situ doped epi used instead of ion implantation for the source/drain?* Implantation into thin sheets would amorphize them completely; amorphized Si sheets cannot regrow into perfect crystal. In-situ doping gives higher active doping without damage.
    2. *Why does the epi grow from the sheet ends only?* The cavity floor is the BDI dielectric and the walls between sheets are inner spacers; the only crystalline surfaces are the sheet ends (and the placeholder).

### D40: Strip liner
![cross-section](../figures/D/D40.svg)
- **Mask:** none.
- **What happens:** The remaining liner is removed from the PMOS side.
- **Why:** Exposes the PMOS cavities for the next liner and mask cycle.
- **How (typical):** Selective SiN etch (hot phosphoric acid or a dry process), stopping on Si, SiGe, and the epi [Xiao].
- **Watch out:** Attack on the inner spacers and gate spacers; the n-epi surface must not be etched.
- **Q&A:**
    1. *Why not keep the liner and pattern it again?* After the epi step its surface is modified and may carry nodules; a fresh liner gives a clean, uniform mask.
    2. *Name the material the liner etch must not touch.* The n+ Si:P epi, the inner spacers, and the gate spacers.

### D41: Epi-block liner deposition (SiN)
![cross-section](../figures/D/D41.svg)
- **Mask:** none.
- **What happens:** A new thin SiN liner covers the wafer, now also over the NMOS epi.
- **Why:** Protects the NMOS epi during PMOS epitaxy.
- **How (typical):** As in D35 [Loubet].
- **Watch out:** As in D35.
- **Q&A:**
    1. *What would happen to the NMOS epi without this liner?* SiGe:B would grow on top of it, counter-doping the n+ region.
    2. *Why is the NMOS epi done first in this flow?* Either order is used; the second epi sees the thermal budget of only one more epi step, so the more temperature-sensitive one is usually last (often SiGe:B, as B diffuses fast).

### D42: Mask 5 (PMOS S/D open): resist coat and exposure
![cross-section](../figures/D/D42.svg)
- **Mask:** Mask 5, dark field: opening over the PMOS half.
- **What happens:** Resist is exposed over the PMOS devices.
- **Why:** The liner is removed only over PMOS.
- **How (typical):** As in D36 [Xiao].
- **Watch out:** As in D36.
- **Q&A:**
    1. *Mask 4 and Mask 5 are complementary. Could one mask be used with resists of opposite tone?* Yes in principle; fabs usually keep separate reticles for flexibility and to avoid changing resist processes.
    2. *What sets the overlay tolerance of this mask?* Half the STI width between the NMOS and PMOS active regions.

### D43: Develop
![cross-section](../figures/D/D43.svg)
- **Mask:** none (pattern from Mask 5).
- **What happens:** The PMOS side opens.
- **Why:** Etch mask for the liner.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Residual resist in the PMOS cavities.
- **Q&A:**
    1. *How is "residual resist in a cavity" detected?* By e-beam or optical inspection after develop, or electrically later as open devices on test structures.
    2. *What does the developer do to unexposed positive resist?* Almost nothing: the unexposed resin stays insoluble in TMAH.

### D44: Etch liner in the PMOS area, strip resist
![cross-section](../figures/D/D44.svg)
- **Mask:** none (resist from Mask 5).
- **What happens:** The liner is removed from the PMOS cavities; resist stripped.
- **Why:** Exposes the PMOS sheet ends.
- **How (typical):** As in D38 [Loubet].
- **Watch out:** As in D38.
- **Q&A:**
    1. *Which surfaces are crystalline in the PMOS cavities now?* The Si sheet ends and the SiGe placeholder tops.
    2. *Why is a short pre-epi clean needed after the strip?* To remove the native oxide on the sheet ends; even 1 nm of oxide stops epitaxial growth.

### D45: PMOS S/D epitaxy (SiGe:B)
![cross-section](../figures/D/D45.svg)
- **Mask:** none (SiN liner blocks NMOS).
- **What happens:** Boron-doped SiGe grows from the PMOS sheet ends and fills the cavities.
- **Why:** Forms the p+ source and drain. The larger SiGe lattice also pushes on the channel, giving compressive strain that raises hole mobility.
- **How (typical):** SiGe:B with Ge about 40 to 60 % (graded) and B about 1×10²⁰ to 1×10²¹ cm⁻³, at about 550 to 650 °C [Barraud; Loubet].
- **Watch out:** Strain transfer to the sheets is weaker than in FinFETs because the sheets are short and released; defects at high Ge content; B diffusion into the channel.
- **Q&A:**
    1. *Why does SiGe in the source/drain strain the PMOS channel?* SiGe has a larger lattice constant than Si; grown epitaxially against the sheet ends it pushes on the channel along its length, which is compressive strain, raising hole mobility.
    2. *Why is the PMOS epi more critical for the channel-release etch (D53)?* It is SiGe, the same family of material as the sacrificial layers; only the inner spacers stop the release etch from reaching it.

### D46: Strip liner
![cross-section](../figures/D/D46.svg)
- **Mask:** none.
- **What happens:** The liner is removed from the NMOS side.
- **Why:** Both epi regions are now free for the CESL and the contacts.
- **How (typical):** Selective SiN etch [Xiao].
- **Watch out:** As in D40.
- **Q&A:**
    1. *After this step, which source/drain regions sit on placeholders?* All four sources (two NMOS, two PMOS); the drains sit on the BDI.
    2. *Why is a CESL deposited next, even though there is no stress engineering goal?* It is the etch stop for the self-aligned contact etch and protects the epi from the oxide etch and the ILD process.

### D47: Dopant activation anneal (spike and millisecond)
![cross-section](../figures/D/D47.svg)
- **Mask:** none.
- **What happens:** A short anneal activates the dopants in the epi and heals defects. The figure does not change.
- **Why:** In-situ doped epi is already largely active, but a short high-temperature anneal raises activation and lowers contact resistance.
- **How (typical):** Spike RTA at about 900 to 1000 °C, often combined with a millisecond laser or flash anneal (surface at about 1100 to 1300 °C for less than a millisecond); temperature limited by Ge interdiffusion and dopant diffusion [Plummer].
- **Watch out:** Every degree of thermal budget moves Ge and dopants; dopant deactivation during later lower-temperature steps (clustering).
- **Q&A:**
    1. *Why use a millisecond anneal?* Activation depends on peak temperature, diffusion on temperature × time. A millisecond at high temperature activates dopants while atoms move less than a nanometre.
    2. *Why could the dummy gate not be the real gate during this anneal?* HfO2 and work-function metals would crystallize, react, and shift the threshold voltage at these temperatures; gate-last avoids this.

### D48: Contact etch stop layer (SiN CESL)
![cross-section](../figures/D/D48.svg)
- **Mask:** none.
- **What happens:** A thin conformal SiN covers the epi, the spacers, and the gate hard mask.
- **Why:** Etch stop for the self-aligned contact etch (D65); protects the epi during the ILD process.
- **How (typical):** ALD or PECVD SiN, about 3 to 5 nm [Xiao].
- **Watch out:** It must be conformal in the narrow gaps between gates; too thick narrows the space for the contact.
- **Q&A:**
    1. *Why is the CESL thinner than in Flow C?* The gap between spacers is only about 20 nm; every nanometre of liner takes space from the contact.
    2. *What role did the CESL also have in 45 to 28 nm planar nodes?* Stress liner: tensile SiN for NMOS and compressive SiN for PMOS improved mobility.

### D49: ILD0 deposition (flowable CVD) and anneal
![cross-section](../figures/D/D49.svg)
- **Mask:** none.
- **What happens:** Oxide fills all gaps between the gates and covers the wafer.
- **Why:** Insulates the source/drain region and gives a surface for the CMP that opens the gates.
- **How (typical):** FCVD oxide with an ozone cure and an anneal at a few hundred °C; HDP-CVD or PECVD caps above [Xiao].
- **Watch out:** Voids in the narrow gaps; anneal temperature limited by the epi (dopant deactivation) and SiGe.
- **Q&A:**
    1. *Why is a void in ILD0 between two gates dangerous?* The contact etch can open into it and metal can fill it, shorting neighbouring contacts.
    2. *What limits the ILD0 anneal temperature at this stage?* The doped epi (deactivation and diffusion) and the Si/SiGe stack (Ge interdiffusion).

### D50: CMP to open the dummy gates
![cross-section](../figures/D/D50.svg)
- **Mask:** none.
- **What happens:** CMP removes the oxide overburden, the CESL, and the gate hard mask, stopping when the a-Si tops are exposed. This is often called poly-open CMP (POC).
- **Why:** Opens access to the dummy gates for the replacement gate.
- **How (typical):** Multi-step CMP (oxide, then SiN and oxide non-selective, then touch-down on a-Si); tight gate-height control [Xiao].
- **Watch out:** The remaining gate height sets the final gate and cap height; dishing between gates.
- **Q&A:**
    1. *Why is gate-height control in this CMP so important?* The gate height after this step becomes the height of the gate trench, which sets the metal gate resistance and the cap thickness that protects the gate from contacts.
    2. *What would happen if the CMP stopped before reaching the a-Si on some gates?* Those dummy gates would not be removed in D51 and those transistors would have no real gate.

---

## Part 7: Replacement metal gate (D51 to D62)

### D51: Dummy a-Si removal
![cross-section](../figures/D/D51.svg)
- **Mask:** none.
- **What happens:** The a-Si dummy gates are etched out, leaving gate trenches between the spacers; the dummy oxide is at the trench bottom.
- **Why:** Opens the space for the real gate.
- **How (typical):** Wet etch in NH4OH or TMAH (or a dry etch), highly selective to SiO2, SiN, and the low-k spacer [Loubet; Xiao].
- **Watch out:** a-Si residues in the trench corners; the dummy oxide must protect the top sheet.
- **Q&A:**
    1. *Why does the dummy oxide stay in place for this etch?* TMAH etches Si fast but SiO2 very slowly; the oxide protects the top Si sheet, which the etch would otherwise attack.
    2. *What is the shape of the opening, seen from above?* A long trench along the gate line, crossing many fins and the STI between them.

### D52: Dummy oxide removal
![cross-section](../figures/D/D52.svg)
- **Mask:** none.
- **What happens:** The thin dummy oxide is removed from the trench bottom, exposing the top sheet and the fin sides.
- **Why:** The real gate dielectric goes directly on clean silicon.
- **How (typical):** Dilute HF or a dry oxide removal (NH3/NF3) [Xiao].
- **Watch out:** ILD0 and spacer loss in the same etch; the I/O devices keep their thick oxide (masked, not drawn).
- **Q&A:**
    1. *Why is this oxide removed while the CESL and spacers stay?* HF etches SiO2 much faster than SiN and SiOCN; the etch is timed for the 2 to 3 nm oxide.
    2. *Why does the ILD0 not disappear in the same HF?* It does lose a few nm at the top; the etch is short, and the ILD0 is tens of nanometres thick.

### D53: Channel release (selective SiGe etch)
![cross-section](../figures/D/D53.svg)
- **Mask:** none.
- **What happens:** The SiGe layers between the sheets are etched away inside the gate trenches. The etch reaches them from the fin sides (normal to the page). The Si sheets now hang free between the inner spacers, anchored in the source/drain epi.
- **Why:** This creates the gate-all-around geometry: every sheet will be surrounded by the gate on all four sides.
- **How (typical):** Highly selective SiGe etch (selectivity to Si above about 100): dry vapour HCl, plasma-free or remote-plasma fluorine chemistry, or wet etches; dry processes avoid sheet sticking [Bao; Release; Loubet].
- **Watch out:** Sheets sticking together or to the BDI (stiction, mainly for wet release and wide sheets); Si sheet thinning; SiGe residues; the etch must not reach the SiGe:B epi (the inner spacers protect it).
- **Q&A:**
    1. *Why is wet channel release risky for wide sheets?* As the liquid dries, capillary forces pull the thin, suspended sheets together; wide, thin sheets are flexible and can stick permanently.
    2. *What protects the source/drain epi from the release etch?* The inner spacers (D27 to D29) seal the ends of the SiGe layers against the epi.
    3. *After release, what holds the sheets in place?* The source/drain epi at both ends of each sheet.

### D54: Interfacial oxide and HfO2 (ALD)
![cross-section](../figures/D/D54.svg)
- **Mask:** none.
- **What happens:** A very thin interfacial SiO2 forms on all Si surfaces, then HfO2 is deposited by ALD around every sheet and on all trench walls.
- **Why:** HfO2 (k about 20 to 25) gives the capacitance of a thin oxide with a physically thicker film, so gate leakage stays low. The interfacial SiO2 keeps a good interface and mobility.
- **How (typical):** Interfacial oxide about 0.5 to 1 nm (chemical oxide or low-temperature oxidation); HfO2 about 1.5 to 2 nm by ALD (HfCl4 or TEMAHf with H2O at about 250 to 300 °C); post-deposition anneal; multi-Vt by thin dipole layers (La2O3 for NMOS, Al2O3 for PMOS) driven in by anneal (extra masks, not drawn) [Plummer; Loubet].
- **Watch out:** Non-uniform thickness between the sheets; the space between sheets (about 9 nm) is shared by the dielectric and the work-function metals on both surfaces.
- **Q&A:**
    1. *HfO2 with k = 22 is 1.8 nm thick on 0.6 nm of SiO2 (k = 3.9). What is the equivalent oxide thickness (EOT)?* EOT = 0.6 + 1.8 × 3.9/22 ≈ 0.6 + 0.32 = 0.92 nm.
    2. *Why must the dielectric be deposited by ALD here?* It must coat the hidden bottom and top surfaces of every sheet through gaps only about 9 nm high; only self-limiting ALD gives a uniform film there.

### D55: p work-function metal (TiN, ALD)
![cross-section](../figures/D/D55.svg)
- **Mask:** none.
- **What happens:** A TiN layer is deposited by ALD on all surfaces; between the sheets it fills the remaining gap completely (pinch-off).
- **Why:** The metal next to the dielectric sets the threshold voltage by its work function. TiN (work function near the valence band edge of Si, about 4.7 to 4.9 eV in the stack) suits PMOS.
- **How (typical):** ALD TiN about 2 to 4 nm (TiCl4 + NH3 at about 400 to 450 °C, or metal-organic precursors); several thicknesses for multiple Vt in many flows [Loubet].
- **Watch out:** Pinch-off between sheets limits how thick the work-function stack can be; the remaining gap above the top sheet must still be open for the fill metal.
- **Q&A:**
    1. *Between two sheets the gap is 9 nm; 2 nm of IL+HfO2 is on each surface. How thick a WFM can be deposited before the gap closes?* The free gap is 9 − 2 × 2 = 5 nm; it closes when each surface carries 2.5 nm.
    2. *Why does GAA push multi-Vt tuning from metal thickness toward dipoles?* There is no room between the sheets for several metal thicknesses; dipole layers a few tenths of a nm thick shift Vt without taking space.

### D56: Mask 6 (NMOS gate open): resist coat and exposure
![cross-section](../figures/D/D56.svg)
- **Mask:** Mask 6, dark field: opening over the NMOS half.
- **What happens:** Resist (in practice an organic planarization layer with resist on top) fills the gate trenches and is exposed over NMOS.
- **Why:** The p-type metal must be removed from the NMOS gates.
- **How (typical):** Organic planarization layer (OPL) plus thin Si-containing anti-reflection coating and resist, 193 nm immersion [Loubet].
- **Watch out:** OPL must fill the narrow gate trenches without voids; the boundary between NMOS and PMOS gates runs inside one gate line (normal to the page), so overlay is tight.
- **Q&A:**
    1. *Why is an OPL used instead of plain resist here?* It fills narrow trenches and planarizes the surface, and it can later be removed by a plasma that does not damage HfO2.
    2. *Where is the N/P boundary along a gate line?* On the STI between the n and p fins; the p-WFM edge must land there.

### D57: Develop
![cross-section](../figures/D/D57.svg)
- **Mask:** none (pattern from Mask 6).
- **What happens:** The NMOS side opens.
- **Why:** Mask for the WFM removal.
- **How (typical):** Resist develop, then pattern transfer into the OPL by plasma [Xiao].
- **Watch out:** OPL residues in NMOS gate trenches.
- **Q&A:**
    1. *What happens if OPL remains in an NMOS trench?* TiN stays there and that NMOS gets a PMOS-like work function: its Vt shifts by hundreds of mV.
    2. *Why is the OPL opened by plasma, not developer?* The OPL is not photosensitive; the patterned resist and the anti-reflection layer act as its mask.

### D58: Remove p-WFM from the NMOS gates, strip resist
![cross-section](../figures/D/D58.svg)
- **Mask:** none (resist and OPL from Mask 6).
- **What happens:** The TiN is etched from the NMOS gates, including from between the sheets (reached from the sides of the fin). The gaps between the NMOS sheets open again. The OPL and resist are stripped.
- **Why:** Leaves p-WFM only in the PMOS gates.
- **How (typical):** Wet etch (H2O2-based mixtures) selective to HfO2; OPL strip in N2/H2 plasma [Loubet].
- **Watch out:** Lateral etch under the OPL along the gate line into the PMOS side; HfO2 damage.
- **Q&A:**
    1. *Why must the TiN etch be isotropic and very selective?* It must remove TiN from between the sheets, reached only sideways, and stop on a 1.5 to 2 nm HfO2 film without thinning it.
    2. *What limits how close the n and p fins can be in a cell?* Partly this step: the lateral etch of TiN along the gate line under the mask edge needs a margin.

### D59: n work-function metal (TiAlC + TiN, ALD)
![cross-section](../figures/D/D59.svg)
- **Mask:** none.
- **What happens:** An Al-containing metal (TiAlC or TiAl) and a thin TiN cap are deposited everywhere. In NMOS they fill the gaps between the sheets; in PMOS they lie on top of the TiN.
- **Why:** Sets the NMOS work function (near the conduction band edge, about 4.1 to 4.3 eV). In PMOS the TiN underneath dominates the work function.
- **How (typical):** ALD TiAlC about 2 to 4 nm plus TiN cap 1 to 2 nm (the cap stops Al oxidation and acts as a barrier for the fill) [Loubet].
- **Watch out:** Al diffusion into the PMOS gates shifts their Vt; total stack thickness between sheets limited by the gap.
- **Q&A:**
    1. *Why does the n-WFM not change the PMOS Vt much, although it is deposited on PMOS too?* The work function is set mostly by the metal within a few nm of the dielectric; in PMOS that is the TiN, which also blocks Al diffusion.
    2. *Why is a TiN cap put on the TiAlC?* TiAlC oxidizes easily; the cap protects it and is a barrier between it and the fill metal.

### D60: Gate fill metal (W) and CMP
![cross-section](../figures/D/D60.svg)
- **Mask:** none.
- **What happens:** A low-resistance metal fills the rest of the gate trench above the top sheet; CMP removes everything above the trench.
- **Why:** The thin work-function metals have high resistance; the fill metal carries the gate signal along the gate line.
- **How (typical):** CVD W (fluorine-free W preferred, so that F does not reach the dielectric); Al or Co in some flows; then metal CMP stopping on the oxide [Xiao; Loubet].
- **Watch out:** Seams or voids in the fill; fluorine attack; the space left for the fill above the top sheet is small, so gate resistance rises.
- **Q&A:**
    1. *Why is fluorine-free W preferred over W from WF6?* Fluorine from WF6 diffuses into the work-function metal and HfO2 and shifts the threshold voltage.
    2. *Where in the gate is the fill metal, and where is it not?* Only above the top sheet (and along the gate line between fins); between the sheets there is only dielectric and work-function metal.

### D61: Gate metal recess
![cross-section](../figures/D/D61.svg)
- **Mask:** none.
- **What happens:** All gate metals and the HfO2 at the trench top are etched down by a few tens of nm.
- **Why:** Makes room for an insulating cap on top of every gate.
- **How (typical):** Dry etch (Cl2/BCl3-based for metals) with a timed recess of about 15 to 30 nm [Xiao].
- **Watch out:** Recess uniformity between short and long gates; metal residues on the spacer sidewalls.
- **Q&A:**
    1. *Why recess the gate instead of depositing the cap on top?* A cap inside the recess lies flush with the ILD; the contact etch can then overlap the gate without reaching it (self-aligned contact).
    2. *What limits the recess depth?* The remaining fill-metal thickness above the top sheet (gate resistance).

### D62: SiN gate cap deposition and CMP
![cross-section](../figures/D/D62.svg)
- **Mask:** none.
- **What happens:** SiN fills the recess; CMP leaves it only on the gates.
- **Why:** The gate cap protects each gate during the drain contact etch (self-aligned contact, SAC). It also makes the gate contact over the active area possible.
- **How (typical):** CVD or ALD SiN about 15 to 30 nm, CMP stopping on oxide [Xiao].
- **Watch out:** Cap erosion during the contact etch (gate-to-contact short); seams in the cap.
- **Q&A:**
    1. *What is a self-aligned contact?* A contact whose opening may overlap the gate, because the etch is selective to the gate cap and spacer; its position between the gates is set by the gates themselves, not by lithography overlay.
    2. *What does SAC allow in the layout?* The contact can be as wide as the space between spacers and does not need overlay margin to the gate: smaller CPP.

---

## Part 8: Middle of line (D63 to D77)

### D63: Mask 7 (drain contact MD): resist coat and exposure
![cross-section](../figures/D/D63.svg)
- **Mask:** Mask 7, dark field: openings over the drains, wider than the space between the gates.
- **What happens:** Resist is exposed over the two drains. Only the drains get front-side contacts; the sources are contacted from the back.
- **Why:** The trench contact (MD) connects the drain epi upward to the signal wiring.
- **How (typical):** EUV; MD openings overlap the neighbouring gate caps on purpose (self-aligned contact) [Yeap].
- **Watch out:** Overlay along the fin is relaxed by SAC; CD in the other direction (along the gate) still matters.
- **Q&A:**
    1. *Why is the MD opening drawn wider than the space between the gates?* The etch stops on the gate caps and spacers, so the final contact width is set by the gate spacing, not by the opening.
    2. *Why do the sources not get front-side contacts in this flow?* They connect to the power rails, which are on the back (backside contacts in D105 and D106). This frees front-side wiring tracks.

### D64: Develop
![cross-section](../figures/D/D64.svg)
- **Mask:** none (pattern from Mask 7).
- **What happens:** The resist opens over the drains.
- **Why:** Etch mask for the contact.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Opening CD and placement.
- **Q&A:**
    1. *What overlay error can SAC not forgive?* A shift along the gate line (normal to the page): the contact may then miss the fin or reach a neighbouring cell.
    2. *Why is CD-SEM measurement harder for contact holes than for lines?* Holes are small and deep; the bottom CD is hard to see, and holes vary more stochastically in EUV.

### D65: Self-aligned contact etch (oxide, then CESL)
![cross-section](../figures/D/D65.svg)
- **Mask:** none (resist from Mask 7).
- **What happens:** The ILD0 oxide is etched down to the CESL on the drain epi, then a short etch opens the CESL. The gate caps and spacers survive.
- **Why:** Opens the drains for the contact metal.
- **How (typical):** C4F6 or C4F8 with O2/Ar: polymer-rich chemistry with oxide:SiN selectivity above about 10 to 20; then a short CH3F/O2 CESL punch [Xiao].
- **Watch out:** Gate-cap erosion at the corners (gate-to-contact short); epi gouging during the CESL punch.
- **Q&A:**
    1. *Why does a polymer-rich fluorocarbon etch stop on SiN?* On SiN the fluorocarbon polymer stays on the surface and blocks the etch, while on SiO2 the oxygen from the film consumes the polymer and etching continues.
    2. *The gate cap is 20 nm and the oxide is 60 nm with selectivity 15 plus 30 % over-etch. How much cap is lost at most?* Over-etch equals 18 nm of oxide; total oxide-equivalent etch over the cap 78 nm / 15 ≈ 5 nm (more at the corners).

### D66: Strip resist and pre-clean
![cross-section](../figures/D/D66.svg)
- **Mask:** none.
- **What happens:** Resist and polymers are removed; the epi surface is cleaned.
- **Why:** The native oxide and residues on the epi would raise contact resistance.
- **How (typical):** Ash, wet clean, then an in-situ dry pre-clean (NH3/NF3 remote plasma or Ar sputter) right before the metal deposition [Xiao].
- **Watch out:** Epi loss in the clean; queue time.
- **Q&A:**
    1. *Why is the last clean done in the metal deposition tool?* So that the surface does not see air (and regrow oxide) between the clean and the Ti deposition.
    2. *Why does even 1 nm of oxide matter here?* It forms a tunnel barrier between metal and epi; at contact areas of only a few hundred nm² it adds a large resistance.

### D67: Ti/TiN liner and TiSi silicide anneal
![cross-section](../figures/D/D67.svg)
- **Mask:** none.
- **What happens:** Ti and TiN are deposited into the contact trenches; an anneal forms a thin titanium silicide at the bottom, where Ti touches the epi.
- **Why:** The silicide gives a low contact resistivity to the heavily doped epi; TiN is the barrier and adhesion layer for the fill.
- **How (typical):** PVD Ti about 3 to 5 nm, ALD TiN about 1 to 2 nm; millisecond or spike anneal forming TiSi (on Si:P) and TiSiGe (on SiGe:B); contact resistivity target about 1×10⁻⁹ Ω·cm² [Plummer; Xiao].
- **Watch out:** The silicide is formed only at the contact bottom, not on the whole source/drain as with the Co salicide of Flow C; liner thickness takes space from the fill.
- **Q&A:**
    1. *Contact area 20 nm × 30 nm, ρc = 1×10⁻⁹ Ω·cm². Contact resistance?* Area = 6×10⁻¹² cm²; R = 1×10⁻⁹ / 6×10⁻¹² ≈ 170 Ω.
    2. *Why has the salicide of Flow C been replaced by a trench-contact silicide?* The source/drain is now epi between gates, covered by CESL and ILD; silicide is only needed where the metal touches it, and forming it late avoids its thermal budget for the gate.

### D68: Cobalt contact fill and CMP
![cross-section](../figures/D/D68.svg)
- **Mask:** none.
- **What happens:** Cobalt fills the contact trenches; CMP leaves it only in the trenches.
- **Why:** Forms the drain contacts (MD).
- **How (typical):** CVD or electroplated Co (W and, increasingly, Ru are also used), then CMP [Xiao]. Production choices are not published for every node.
- **Watch out:** Seams in narrow trenches; Co corrosion in the CMP slurry; recess.
- **Q&A:**
    1. *Why can Co or Ru beat W in narrow contacts, although bulk W and Co have similar resistivity?* W needs a thicker barrier and nucleation layer; Co or Ru can use thinner liners, leaving more of the small cross-section for the conductor.
    2. *What is the MD in a standard cell?* The trench contact on the source/drain, running along the gate direction between two gates.

### D69: Contact recess and SiC cap
![cross-section](../figures/D/D69.svg)
- **Mask:** none.
- **What happens:** The contact metal is recessed a few nm and capped with a dielectric different from the gate cap (here SiC/SiCN), then planarized.
- **Why:** With two different caps, a via etch can open one kind of cap while the other survives. This allows a gate contact directly over the active area without shorting to the neighbouring MD (contact over active gate, COAG).
- **How (typical):** Metal dry etch-back about 5 to 15 nm, CVD SiC or SiCN, CMP [Pat].
- **Watch out:** Recess uniformity; cap seams.
- **Q&A:**
    1. *What does COAG save?* Without it, gate contacts must be placed over STI, outside the active area, which makes the cell taller.
    2. *Why must the gate cap and the MD cap be different materials?* The VG etch must cut SiN (gate cap) but not SiC (MD cap), and the VD etch the reverse; one material for both would let a misaligned via short gate and drain.

### D70: MOL etch stop and oxide deposition
![cross-section](../figures/D/D70.svg)
- **Mask:** none.
- **What happens:** A thin etch-stop layer and an oxide layer are deposited.
- **Why:** This is the dielectric for the vias (VG and VD) that connect gates and contacts to M0.
- **How (typical):** SiCN about 5 to 10 nm, PECVD oxide about 20 to 40 nm [Xiao].
- **Watch out:** Thickness sets the via height (resistance and capacitance).
- **Q&A:**
    1. *Why is the MOL via level a separate layer from M0?* It allows different metals (W or Ru vias, Cu lines) and self-aligned via etches onto the caps.
    2. *What is the job of the etch-stop layer under the oxide?* Uniform stopping of the via etch across the wafer before the cap-selective etch.

### D71: Mask 8 (gate contact VG, over active): resist coat and exposure
![cross-section](../figures/D/D71.svg)
- **Mask:** Mask 8, dark field: one opening over an NMOS gate (the inverter input).
- **What happens:** Resist is exposed over the gate that receives the input signal. The gate line continues normal to the page into the PMOS gate, so one contact serves both.
- **Why:** The gate needs a connection to the input wiring.
- **How (typical):** EUV [Yeap].
- **Watch out:** Overlay to the gate (via must stay on the gate cap).
- **Q&A:**
    1. *Why is one gate contact enough for an inverter?* The NMOS and PMOS gates are one continuous gate line across both fins (normal to the page).
    2. *Why is this contact "over active"?* It sits on the gate directly above the channel region, not on an extension of the gate over STI.

### D72: Develop
![cross-section](../figures/D/D72.svg)
- **Mask:** none (pattern from Mask 8).
- **What happens:** A small hole opens in the resist over the gate.
- **Why:** Etch mask for VG.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Missing holes (EUV stochastics).
- **Q&A:**
    1. *Why are small contact holes the most sensitive features to EUV stochastics?* Few photons land in each small hole; a statistical shortfall leaves the hole closed.
    2. *How can a missing hole be found before it kills a die?* E-beam inspection on sampled areas and electrical test structures (via chains).

### D73: VG etch through the gate cap, strip resist
![cross-section](../figures/D/D73.svg)
- **Mask:** none (resist from Mask 8).
- **What happens:** The oxide, the etch stop, and the SiN gate cap are etched; the etch lands on the gate metal. The resist is stripped.
- **Why:** Opens the gate for the via.
- **How (typical):** Fluorocarbon etches tuned to cut SiN but not SiC (the neighbouring MD caps) [Pat].
- **Watch out:** Etch reaching the MD on either side; landing too deep into the gate metal.
- **Q&A:**
    1. *A VG misaligned by 3 nm toward the drain sees which materials?* The SiN gate cap, the spacer top, and partly the SiC cap of the MD; the selective etch opens the SiN and stops on SiC, so the MD stays isolated.
    2. *Why is the VG etched in a separate litho loop from VD?* They need different etch chemistries (SiN cap vs SiC cap), and splitting relaxes the pitch between neighbouring holes.

### D74: Mask 9 (drain via VD): resist coat and exposure
![cross-section](../figures/D/D74.svg)
- **Mask:** Mask 9, dark field: openings over the two drain contacts.
- **What happens:** Resist is exposed over the MDs.
- **Why:** The drains need vias to M0 (the output net).
- **How (typical):** EUV [Yeap].
- **Watch out:** Overlay to MD.
- **Q&A:**
    1. *Which net do the two VDs belong to?* The inverter output: NMOS drain and PMOS drain are joined in M0.
    2. *Why not let the VD land on the epi directly?* The MD spreads the contact over the whole epi width (along the gate) for low resistance; the via is much smaller.

### D75: Develop
![cross-section](../figures/D/D75.svg)
- **Mask:** none (pattern from Mask 9).
- **What happens:** Holes open over the drains.
- **Why:** Etch mask for VD.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** As in D72.
- **Q&A:**
    1. *What is a via chain test structure?* Thousands of vias connected in series; one open via shows as an open circuit, which measures via yield.
    2. *Why is the resist in D74 thicker over the VG hole location than elsewhere?* The VG hole from D73 is filled with resist when it is coated.

### D76: VD etch through the contact cap, strip resist
![cross-section](../figures/D/D76.svg)
- **Mask:** none (resist from Mask 9).
- **What happens:** The oxide, the etch stop, and the SiC MD cap are etched; the etch lands on the Co contact. The resist is stripped.
- **Why:** Opens the drain contacts for the via.
- **How (typical):** Etch tuned to cut SiC but not the SiN gate cap [Pat].
- **Watch out:** Over-etch into the gate cap near misaligned vias.
- **Q&A:**
    1. *Why does the VD etch stop on the SiN gate cap?* Its chemistry is chosen to etch SiC/SiCN much faster than SiN, the reverse of the VG etch.
    2. *What would happen if both caps were SiN?* A VD shifted toward the gate would open the gate cap and short drain and gate.

### D77: Via liner, W fill, and CMP (VG and VD)
![cross-section](../figures/D/D77.svg)
- **Mask:** none.
- **What happens:** A thin TiN liner and W fill both via types; CMP leaves the metal only in the vias.
- **Why:** Completes the vertical connections from gate and drain to M0.
- **How (typical):** ALD TiN about 1 to 2 nm, CVD W; barrier-less Ru is an alternative at the smallest dimensions [Xiao].
- **Watch out:** Voids in narrow vias; via resistance (a large part of the total path resistance at this node).
- **Q&A:**
    1. *A W via is 12 nm wide and 25 nm tall; W resistivity in such a small via is about 20 µΩ·cm. Resistance?* R = ρL/A = 20×10⁻⁶ × 25×10⁻⁷ / (12×10⁻⁷)² ≈ 35 Ω (liner excluded).
    2. *Why is resistivity in a 12 nm via higher than the bulk value of W (5.3 µΩ·cm)?* Electron scattering at surfaces and grain boundaries dominates when the dimension approaches the electron mean free path.

---

## Part 9: Front-side interconnect (D78 to D96)

### D78: SiCN etch stop and SiCOH low-k (M0 level)
![cross-section](../figures/D/D78.svg)
- **Mask:** none.
- **What happens:** A SiCN etch-stop layer and a low-k SiCOH film are deposited.
- **Why:** M0 is the tightest metal level; low-k reduces the line-to-line capacitance.
- **How (typical):** PECVD SiCN about 5 to 15 nm; PECVD SiCOH (from methyl-silane precursors) with k about 2.7 to 3.0 at the tightest levels (porous ULK with k about 2.4 to 2.5 is used where damage can be controlled), about 30 to 40 nm [Xiao].
- **Watch out:** Low-k films are mechanically weak and are damaged (k rises) by plasma and ash; adhesion.
- **Q&A:**
    1. *Why is SiCOH used instead of the spin-on low-k of Flow C?* PECVD SiCOH has better mechanical strength, uniformity, and integration in the same tools as the cap films; spin-on low-k was largely abandoned after the 90 to 65 nm nodes.
    2. *Why is a lower-k film not always better at the tightest levels?* Porous films are weaker, get damaged by etch and ash, and let metal and moisture diffuse in; at 20 to 30 nm pitch, reliability often favours a denser film.

### D79: Mask 10 (M0): resist coat and EUV exposure
![cross-section](../figures/D/D79.svg)
- **Mask:** Mask 10, dark field: the M0 line segments.
- **What happens:** Resist is exposed where M0 lines run. In this cut, M0 runs along the fin: one segment carries the input (on the VG), a long segment joins the two drains (the output).
- **Why:** M0 does the local wiring inside the standard cell.
- **How (typical):** M0 pitch about 20 to 28 nm: EUV single exposure, EUV double patterning, or SALELE (self-aligned litho-etch litho-etch) [Yeap; Xiao].
- **Watch out:** Tip-to-tip distance between line ends; stochastic defects.
- **Q&A:**
    1. *Why does M0 run parallel to the fins (along this cut)?* In the standard cell, M0 tracks run along the cell (horizontal), crossing the vertical gates; that is why a cut along the fin shows M0 as long segments.
    2. *With backside power, what happens to the M0 tracks used for VDD and VSS in a front-side design?* They are freed for signals, or the cell becomes shorter; this is a main area gain of backside power.

### D80: Develop
![cross-section](../figures/D/D80.svg)
- **Mask:** none (pattern from Mask 10).
- **What happens:** The M0 openings appear in the resist.
- **Why:** Etch mask for the trenches.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Line-end shortening.
- **Q&A:**
    1. *What is line-end shortening?* The end of a printed line pulls back from its drawn position because of diffraction and acid diffusion; OPC compensates by extending line ends.
    2. *Why is tip-to-tip spacing hard to print?* Two facing line ends interact optically like a small, two-dimensional feature that is harder to resolve than a long space.

### D81: M0 trench etch, strip resist
![cross-section](../figures/D/D81.svg)
- **Mask:** none (resist from Mask 10).
- **What happens:** The SiCOH and the SiCN are etched; the trenches land on the VG and VD vias. The resist is stripped.
- **Why:** Forms the trenches for M0.
- **How (typical):** C4F8/Ar/N2 or CF4-based etch; low-damage strip (N2/H2 or CO2, not O2) [Xiao].
- **Watch out:** Low-k damage (carbon depletion raises k); trench bottom roughness.
- **Q&A:**
    1. *Why is an O2 ash avoided on SiCOH?* Oxygen radicals remove the methyl groups from the film surface, turning it into a SiO2-like, moisture-absorbing layer with higher k.
    2. *What is the trench aspect ratio for a 12 nm wide, 30 nm deep line?* 2.5.

### D82: Barrier and liner, Cu fill (ECP), anneal
![cross-section](../figures/D/D82.svg)
- **Mask:** none.
- **What happens:** A barrier (TaN) and a liner (Co or Ru) line the trenches; Cu fills them by electroplating; an anneal grows the Cu grains.
- **Why:** The barrier stops Cu diffusion into the dielectric; the liner helps Cu wet the surface and fill without voids and improves electromigration.
- **How (typical):** ALD or PVD TaN about 1 to 2 nm; CVD Co or Ru liner about 1 to 2 nm; thin PVD Cu seed; ECP Cu with accelerator, suppressor, and leveler additives (bottom-up fill); anneal about 200 to 400 °C [Xiao]. Ru or Mo lines (without barrier) are studied for the tightest pitches.
- **Watch out:** At 10 to 12 nm line width the barrier and liner take a large part of the cross-section, and Cu resistivity rises due to surface and grain-boundary scattering.
- **Q&A:**
    1. *A 12 nm wide, 24 nm tall trench has 2 nm of barrier plus liner on the sides and bottom. What fraction of the cross-section is Cu?* Cu = (12 − 4) × (24 − 2) = 176 nm² of 288 nm² ≈ 61 %.
    2. *Why does a Co or Ru liner improve Cu electromigration?* Cu adheres strongly to it, which reduces Cu diffusion along the interface, a main electromigration path.

### D83: M0 CMP and dielectric cap
![cross-section](../figures/D/D83.svg)
- **Mask:** none.
- **What happens:** CMP removes Cu and barrier outside the trenches; a SiCN cap seals the Cu.
- **Why:** Isolates the lines; the cap blocks Cu diffusion and is the etch stop for the next via.
- **How (typical):** Three-step Cu CMP (bulk Cu, barrier, buff); often a selective Co cap on the Cu before the SiCN, for electromigration [Xiao].
- **Watch out:** Dishing and erosion; Cu corrosion; low-k damage by CMP.
- **Q&A:**
    1. *Why is the top surface of the Cu the weakest point for electromigration?* The Cu/cap interface is the fastest diffusion path; a metal cap (Co) bonded to Cu slows it.
    2. *What is the job of the SiCN cap during the next via etch?* Etch stop: the via etch stops on it everywhere, then a short punch opens it only at the via bottoms.

### D84: Low-k and TiN hard mask (V0/M1 level)
![cross-section](../figures/D/D84.svg)
- **Mask:** none.
- **What happens:** A thicker SiCOH layer (for the V0 vias and the M1 trenches) and a TiN hard mask are deposited.
- **Why:** V0 and M1 are made together by dual damascene. The TiN hard mask carries the trench pattern, so no resist ash ever touches the low-k trench walls (trench-first metal hard mask) [Xiao].
- **How (typical):** SiCOH about 50 to 70 nm; TiN about 10 to 30 nm [Xiao].
- **Watch out:** TiN stress bends narrow low-k lines (line wiggling).
- **Q&A:**
    1. *What is "trench-first metal hard mask" (TFMHM)?* The trench pattern is first etched into a thin TiN layer only; later the via is printed and etched, and finally the trench is etched through the TiN openings, so the low-k is exposed to plasma only once.
    2. *Why does a metal hard mask also help the via etch?* Vias are self-aligned to the trench in one direction: the via etch cannot open outside the TiN openings.

### D85: Mask 11 (M1 trench): resist coat and EUV exposure
![cross-section](../figures/D/D85.svg)
- **Mask:** Mask 11, dark field: M1 lines.
- **What happens:** Resist is exposed where M1 runs. M1 runs normal to the page, so its lines appear as a row of small trenches.
- **Why:** M1 connects cells and pins in the vertical direction.
- **How (typical):** M1 pitch about 28 to 36 nm, EUV [Yeap].
- **Watch out:** Overlay to M0 (the V0 must land on both).
- **Q&A:**
    1. *Why do neighbouring metal levels run in perpendicular directions?* It lets any two points be connected with few vias and keeps parallel lines (and coupling) on the same level only.
    2. *Why do all M1 tracks appear in this cut, even unused ones?* The tracks are a regular grating printed everywhere for lithography; unused segments are electrically floating or removed with a cut mask.

### D86: Develop
![cross-section](../figures/D/D86.svg)
- **Mask:** none (pattern from Mask 11).
- **What happens:** Openings in the resist over the M1 tracks.
- **Why:** Mask for the TiN etch.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Pattern collapse of narrow resist lines.
- **Q&A:**
    1. *What is the aspect ratio limit for resist lines against collapse?* About 2 to 3 (height to width); thin EUV resists stay within it.
    2. *Why does pattern collapse happen during drying?* Capillary forces from the rinse liquid between lines pull neighbouring lines together.

### D87: TiN hard mask etch, strip resist
![cross-section](../figures/D/D87.svg)
- **Mask:** none (resist from Mask 11).
- **What happens:** The TiN is opened over the M1 tracks; the resist is stripped while the low-k is still covered.
- **Why:** The trench pattern is stored in the TiN.
- **How (typical):** Cl2-based etch for TiN, stopping in the top of the SiCOH; resist strip [Xiao].
- **Watch out:** TiN residues; CD bias.
- **Q&A:**
    1. *Why is the resist strip harmless to the low-k here?* The low-k surface is covered by TiN except in the narrow openings, where only the flat top is exposed briefly.
    2. *What is stored in the TiN after this step?* The full M1 trench pattern.

### D88: Mask 12 (V0 via): resist coat and EUV exposure
![cross-section](../figures/D/D88.svg)
- **Mask:** Mask 12, dark field: V0 vias.
- **What happens:** Resist fills the TiN openings; it is exposed at the two via positions (input and output nets).
- **Why:** Defines where M1 connects down to M0.
- **How (typical):** EUV; via openings may be drawn larger along the trench, as the TiN trims them [Xiao].
- **Watch out:** Overlay to M0 below and M1 above.
- **Q&A:**
    1. *Which nets does each V0 belong to?* The left V0 carries the input (M0 segment on the VG), the right one the output (the long M0 segment).
    2. *Why can the via be printed larger than its final size?* In the direction across the trench the TiN edges limit the opening (self-aligned via).

### D89: Develop
![cross-section](../figures/D/D89.svg)
- **Mask:** none (pattern from Mask 12).
- **What happens:** Two openings appear in the resist.
- **Why:** Mask for the partial via etch.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Resist in the TiN openings must be thick enough elsewhere.
- **Q&A:**
    1. *Why is the resist over the TiN openings thicker than over the TiN?* It fills the openings, adding their depth.
    2. *What would a missing via cause?* An open circuit between M1 and M0 for that net.

### D90: Partial via etch
![cross-section](../figures/D/D90.svg)
- **Mask:** none (resist from Mask 12).
- **What happens:** The vias are etched part of the way into the SiCOH.
- **Why:** The via must end up deeper than the trench; the following trench etch carries both down together.
- **How (typical):** Fluorocarbon low-k etch, timed [Xiao].
- **Watch out:** Depth control (via depth sets V0 resistance and landing).
- **Q&A:**
    1. *Why not etch the via all the way now?* In the next step the trench etch also deepens the via; etching it to the cap now would over-etch the cap later.
    2. *What controls the final via depth?* The partial-via depth plus the trench depth, ending on the SiCN cap.

### D91: Strip resist, trench and via etch (dual damascene)
![cross-section](../figures/D/D91.svg)
- **Mask:** none (TiN hard mask from Mask 11).
- **What happens:** The resist is stripped. The trench etch through the TiN openings cuts the M1 trenches and, at the same time, carries the vias down to the SiCN cap; a short punch opens the cap at the via bottoms.
- **Why:** Trench and via are formed together for one metal fill.
- **How (typical):** Fluorocarbon low-k etch, then SiCN punch; low-damage strip [Xiao].
- **Watch out:** Via landing on M0 with partial overlap; low-k damage at the trench bottom.
- **Q&A:**
    1. *Why is dual damascene cheaper than separate via and line levels?* One barrier, one Cu fill, and one CMP serve both the via and the line.
    2. *What would happen if the cap punch also hit M0 too hard?* Cu sputters onto the via walls and into the low-k, a reliability risk.

### D92: Barrier and liner, Cu fill
![cross-section](../figures/D/D92.svg)
- **Mask:** none.
- **What happens:** Barrier, liner, seed, and electroplated Cu fill vias and trenches together.
- **Why:** Forms V0 and M1 in one fill.
- **How (typical):** As in D82 [Xiao].
- **Watch out:** Voids at the via bottom; the TiN hard mask is still on top and is removed in the CMP.
- **Q&A:**
    1. *Why is the via bottom the hardest place to fill?* It is the narrowest, deepest point; the seed is thinnest there, and ECP additives must make the bottom grow faster than the walls.
    2. *What is "superfill" in Cu ECP?* Additive-driven bottom-up growth: accelerator collects at the bottom of a feature, suppressor slows the top surface, so the feature fills from the bottom before the top closes.

### D93: Cu CMP (removes TiN) and dielectric cap
![cross-section](../figures/D/D93.svg)
- **Mask:** none.
- **What happens:** CMP removes the Cu overburden and the TiN hard mask; a SiCN cap is deposited.
- **Why:** Completes V0 and M1.
- **How (typical):** As in D83, with an additional step for TiN [Xiao].
- **Watch out:** TiN residues causing shorts; erosion of narrow lines.
- **Q&A:**
    1. *Why must all TiN be removed?* TiN is a conductor; remaining TiN would short neighbouring lines.
    2. *Where is the M0 to M1 connection for the output net in this cut?* At the right V0, over the middle STI, on the long M0 output segment.

### D94: V1 and M2 (repeat of D84 to D93)
![cross-section](../figures/D/D94.svg)
- **Mask:** V1 and M2 masks (not numbered here; same sequence as D84 to D93).
- **What happens:** The next dual-damascene level is built: V1 vias land on M1, M2 lines run along the cut again.
- **Why:** More wiring levels connect cells over longer distances.
- **How (typical):** As in D84 to D93, pitch slightly larger at M2 [Yeap].
- **Watch out:** As before.
- **Q&A:**
    1. *Why are the lowest levels the most expensive?* They have the smallest pitch, so they need EUV and often multiple patterning per level.
    2. *How many patterning steps does one dual-damascene level need here?* At least two (trench and via); more with multiple patterning or cut masks.

### D95: Upper metal levels (M3 and above)
![cross-section](../figures/D/D95.svg)
- **Mask:** many (not numbered here).
- **What happens:** The remaining signal levels are built. They are drawn as one thicker level.
- **Why:** Global signal wiring and clock distribution; with backside power the front side no longer carries the power grid.
- **How (typical):** A real chip has about 15 or more metal levels, with pitch and thickness growing toward the top; super-high-performance MIM capacitors sit in the upper levels on N2 [Yeap; Xiao].
- **Watch out:** Cumulative stress and wafer bow, which later matter for bonding.
- **Q&A:**
    1. *Why are upper levels thicker and wider?* Long wires need low resistance; their pitch is relaxed because few long wires are needed.
    2. *What is the main front-side change brought by backside power?* The thick power grid and power rails move to the back, so the front-side levels carry only signals; fewer congested tracks, less IR drop.

### D96: Bonding dielectric deposition and CMP
![cross-section](../figures/D/D96.svg)
- **Mask:** none.
- **What happens:** A dielectric layer is deposited on the top of the front-side stack and polished extremely flat.
- **Why:** The front side will be bonded directly to a carrier wafer (fusion bonding), which needs flat, clean, activated dielectric surfaces.
- **How (typical):** PECVD SiO2 or SiCN, CMP to sub-nanometre roughness (about 0.5 nm RMS or less) [BSPDN; Pat].
- **Watch out:** Particles and topography cause unbonded areas (voids); deposition temperature limited to about 400 °C by the Cu/low-k below.
- **Q&A:**
    1. *Why must the surface be so flat for fusion bonding?* The bond forms by van der Waals and then covalent bonds between atomically close surfaces; any step or particle keeps the surfaces apart over a large area.
    2. *Why is the temperature limit about 400 °C from now on?* Cu/low-k interconnects degrade above it (Cu diffusion, low-k damage, stress voiding).

---

## Part 10: Bonding, flip, and the backside (D97 to D112)

### D97: Carrier wafer bonding and anneal
![cross-section](../figures/D/D97.svg)
- **Mask:** none.
- **What happens:** A blank Si carrier wafer with a dielectric surface is bonded to the front of the device wafer.
- **Why:** After the substrate is removed, the devices and interconnects are only a few micrometres thick; the carrier holds them for the rest of the process and in the final chip.
- **How (typical):** Plasma activation of both surfaces, room-temperature contact bonding, anneal at about 300 to 400 °C to strengthen the bond [Intel; BSPDN; Pat].
- **Watch out:** Bonding distortion: the wafer is stretched non-uniformly by a few ppm, which shifts all features and makes overlay of the backside layers difficult [BSPDN].
- **Q&A:**
    1. *Why does the carrier wafer stay in the final product?* The device layer is too thin to handle alone; the carrier is the mechanical body of the chip.
    2. *What is bonding-induced distortion and why does it matter?* Non-uniform in-plane displacement of the device layer from bonding forces; backside lithography must align to front-side features that are no longer where they were.

### D98: Flip the wafer
![cross-section](../figures/D/D98.svg)
- **Mask:** none.
- **What happens:** The bonded pair is turned over. The original substrate is now on top; the carrier is at the bottom. Everything is drawn upside down from here on.
- **Why:** All further work is done on the back of the transistor layer.
- **How (typical):** Handled by the tools as a normal wafer; the carrier is the new "bottom" [Intel; Pat].
- **Watch out:** From now on, transistors and front interconnect lie under the work; no high-temperature steps are allowed.
- **Q&A:**
    1. *In the flipped figure, which material lies directly under the original substrate?* The STI and the SiGe etch-stop layer, with the Si cap and the BDI below them.
    2. *Which side of the chip will connect to the package?* The back (top of the figure now): power comes in through bumps on the backside and the backside metal.

### D99: Backside grinding
![cross-section](../figures/D/D99.svg)
- **Mask:** none.
- **What happens:** Most of the original substrate is ground away (drawn much shorter than real).
- **Why:** Removes hundreds of micrometres quickly before slower, more precise processes.
- **How (typical):** Coarse and fine grinding from about 775 µm to a few µm, with tight total thickness variation; then CMP [BSPDN].
- **Watch out:** Thickness variation across the wafer (TTV), grinding damage, edge chipping.
- **Q&A:**
    1. *Why can grinding not go all the way to the device layer?* Grinding variation across a wafer is about 1 µm; the device layer is only tens of nm below the etch-stop, so the last micrometres are removed by selective etches.
    2. *What is TTV?* Total thickness variation: the difference between the thickest and thinnest point of the wafer.

### D100: Si removal, stop on the SiGe etch-stop layer
![cross-section](../figures/D/D100.svg)
- **Mask:** none.
- **What happens:** CMP and a selective wet etch remove the remaining substrate. The etch stops on the SiGe etch-stop layer over the device regions and on the STI oxide.
- **Why:** Brings the back surface to the same level everywhere, a few tens of nm from the devices.
- **How (typical):** CMP, then TMAH or another alkaline Si etch, which slows strongly on SiGe and stops on oxide [Pat]. Reported thinning in other schemes leaves about 500 nm of Si [BSPDN].
- **Watch out:** Pinholes or thin spots in the etch-stop let the etch reach the devices.
- **Q&A:**
    1. *Why does the STI stick out above the etch-stop after this step?* The STI trenches were etched deeper than the etch-stop layer (D9); the Si around their bottoms is gone, so they protrude.
    2. *What sets the uniformity of the thinning now?* The epitaxial etch-stop layer, not the grinder: the selective etch converts thickness variation into a flat stop.

### D101: Remove the SiGe etch-stop layer
![cross-section](../figures/D/D101.svg)
- **Mask:** none.
- **What happens:** The SiGe etch-stop layer is removed selectively; the Si cap is exposed.
- **Why:** Opens the way to the Si cap and the placeholders.
- **How (typical):** Selective SiGe etch (vapour HCl or a wet SiGe etch) stopping on Si [Pat].
- **Watch out:** Etch must stop on the Si cap without roughening it.
- **Q&A:**
    1. *Why is the placeholder not attacked here, although it is also SiGe?* It is still buried under the Si cap.
    2. *Name the two selective stops used so far in the thinning.* Si etch stopping on SiGe (D100), then SiGe etch stopping on Si (D101).

### D102: Remove the Si cap (placeholders exposed)
![cross-section](../figures/D/D102.svg)
- **Mask:** none.
- **What happens:** The Si cap is etched away selectively; the etch stops on the BDI, the STI, and the SiGe placeholders, which now stand out.
- **Why:** The device layer is now covered only by its dielectrics (BDI, STI) and the placeholders.
- **How (typical):** TMAH-type Si etch, selective to SiGe and dielectrics [Pat].
- **Watch out:** Any Si left under the BDI would be a leakage path; the BDI must not be thinned.
- **Q&A:**
    1. *Why was the Si cap needed at all?* It gave a silicon surface for the high-Ge SiGe and stack epitaxy and held the placeholders, which must reach the etch-stop level.
    2. *After this step, what separates the gates from the back surface?* Only the BDI (about 10 nm) and the inner and outer spacers.

### D103: Backside dielectric deposition
![cross-section](../figures/D/D103.svg)
- **Mask:** none.
- **What happens:** A dielectric (a thin SiN liner plus oxide) covers the back surface and buries the placeholders.
- **Why:** Insulates the back of the device layer and forms the layer in which the backside contacts sit.
- **How (typical):** Low-temperature PECVD or flowable oxide, at or below about 400 °C [Pat].
- **Watch out:** Temperature limit (front-side Cu/low-k); adhesion to the BDI.
- **Q&A:**
    1. *Why can no thermal oxide be grown on the backside here?* It needs 800 °C or more, far above the 400 °C limit of the front-side interconnect.
    2. *Why is the dielectric deposited thicker than the placeholder height?* So that CMP can planarize it and stop exactly at the placeholder tips.

### D104: Backside CMP (placeholder tips open)
![cross-section](../figures/D/D104.svg)
- **Mask:** none.
- **What happens:** CMP planarizes the dielectric (and the STI tops) until the placeholder tips are exposed.
- **Why:** Opens the placeholders for removal without any lithography.
- **How (typical):** Oxide CMP with endpoint at the SiGe tips [Pat].
- **Watch out:** Under-polish leaves some placeholders closed (open contact); over-polish thins the dielectric.
- **Q&A:**
    1. *What makes the backside contact "self-aligned"?* Its position is that of the placeholder, which was patterned on the front side aligned to the gates; no backside lithography sets it.
    2. *What would happen with a backside litho step here instead?* Bonding distortion and backside overlay errors would shift the contact toward the gates, risking shorts [Pat].

### D105: Placeholder removal (self-aligned contact holes)
![cross-section](../figures/D/D105.svg)
- **Mask:** none.
- **What happens:** The SiGe placeholders are etched out. The holes land directly on the bottom of the source epi.
- **Why:** Opens the path for the backside contacts to the sources.
- **How (typical):** Selective SiGe etch (vapour HCl or similar), stopping on Si:P and, for PMOS, on SiGe:B of different composition or doping [Pat].
- **Watch out:** Selectivity against the PMOS SiGe:B epi; residues at the hole bottom.
- **Q&A:**
    1. *Why does the NMOS hole stop easily on the epi?* Si:P is silicon; SiGe etches many times faster than Si.
    2. *What is the most difficult stop of this step?* The PMOS source, because SiGe:B is chemically similar to the placeholder; the contrast comes from different Ge content and heavy B doping.

### D106: Backside contact: silicide, liner, W fill, CMP
![cross-section](../figures/D/D106.svg)
- **Mask:** none.
- **What happens:** Ti/TiN lines the holes; a thin silicide forms on the epi; W fills the holes; CMP removes the overburden.
- **Why:** Low-resistance contacts from the backside to every source.
- **How (typical):** Ti/TiN, low-temperature or laser silicidation (the 400 °C limit applies), W or Ru fill, CMP [Pat].
- **Watch out:** Contact resistance with a low-temperature silicide; shorts to the gate through thin spacers.
- **Q&A:**
    1. *Why is this contact shorter than a front-side power connection would be?* A front-side connection goes up through MD, VD, M0, and many vias to the top metal; the backside contact goes straight from the source to the rail a few tens of nm away.
    2. *Why is silicide formation harder here than in D67?* The whole wafer, including Cu/low-k, sees the anneal; only about 400 °C (or a very short laser anneal) is allowed.

### D107: Backside etch stop and low-k
![cross-section](../figures/D/D107.svg)
- **Mask:** none.
- **What happens:** SiCN and a dielectric layer are deposited for the first backside metal level.
- **Why:** Insulator for the backside power rails (BM0).
- **How (typical):** PECVD SiCN and SiCOH or oxide below 400 °C [Pat].
- **Watch out:** As for front-side levels.
- **Q&A:**
    1. *Why can the backside metal use larger pitch than the front side?* It carries only power (wide, low-resistance lines) and a few signals; it does not need the dense routing of M0 to M2.
    2. *What does the etch stop do here?* Stops the trench etch uniformly before the punch to the contacts.

### D108: Mask 13 (backside power rail BM0): resist coat and exposure
![cross-section](../figures/D/D108.svg)
- **Mask:** Mask 13, dark field: the VSS and VDD rails.
- **What happens:** Resist is exposed over the two rails: VSS under the NMOS, VDD under the PMOS.
- **Why:** The rails connect all backside contacts of a cell row to the power grid.
- **How (typical):** 193 nm immersion or EUV; alignment to front-side marks seen through the thin device layer; high-order overlay corrections for bonding distortion [BSPDN].
- **Watch out:** Overlay residuals after bonding are the main backside litho problem.
- **Q&A:**
    1. *Why can backside litho see the front-side alignment marks?* After thinning, the device layer is only a fraction of a micrometre thick and transparent enough to the alignment light (or marks are opened by etch).
    2. *What is a high-order overlay correction?* A position correction that varies across the wafer and the field (not just shift, rotation, scale), compensating non-uniform distortion.

### D109: Develop
![cross-section](../figures/D/D109.svg)
- **Mask:** none (pattern from Mask 13).
- **What happens:** Openings over the two rails.
- **Why:** Etch mask for the trenches.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** CD and overlay check before etch.
- **Q&A:**
    1. *Which contacts land on the VSS rail?* The two NMOS sources.
    2. *Which contacts land on the VDD rail?* The two PMOS sources.

### D110: BM0 trench etch, strip resist
![cross-section](../figures/D/D110.svg)
- **Mask:** none (resist from Mask 13).
- **What happens:** The dielectric and SiCN are etched; the trenches expose the backside contacts.
- **Why:** Forms the rail trenches.
- **How (typical):** Fluorocarbon etch and low-damage strip [Xiao].
- **Watch out:** Etch depth uniformity.
- **Q&A:**
    1. *Why is the rail trench much wider than the contacts?* The rail must carry the current of a whole cell row with low IR drop.
    2. *What would a too-shallow trench cause?* Some contacts stay covered by SiCN: open source connections.

### D111: Barrier, Cu fill, CMP (backside power rails)
![cross-section](../figures/D/D111.svg)
- **Mask:** none.
- **What happens:** Barrier, liner, and Cu fill the trenches; CMP leaves the VSS and VDD rails.
- **Why:** The rails are the first level of the backside power network, a few tens of nm from the transistors.
- **How (typical):** As in D82 and D83 [Xiao].
- **Watch out:** As for front-side Cu.
- **Q&A:**
    1. *Why does backside power reduce IR drop?* Current reaches the transistors through a few thick backside levels instead of a dozen thin front-side levels and vias.
    2. *Intel reported that front-side power wiring used up to about 20 % of the front-side resources. What does freeing it do?* More routing for signals, or smaller cells [Intel].

### D112: Backside upper metal (BM1, thick power grid)
![cross-section](../figures/D/D112.svg)
- **Mask:** BM1 and via masks (not numbered here).
- **What happens:** Thick backside metal levels form the power grid; vias connect them to the rails.
- **Why:** Distributes power across the chip with very low resistance.
- **How (typical):** A few thick Cu levels, micrometres thick near the top [Intel; BSPDN].
- **Watch out:** Stress and wafer warpage from thick Cu.
- **Q&A:**
    1. *Why are there only a few backside levels?* Power distribution needs wide, thick lines and few crossings, not dense routing.
    2. *Where do signals leave the chip in this scheme?* Through the backside bumps as well, via dedicated paths (through-device connections not drawn here) to the front-side signal wiring.

---

## Part 11: Passivation and bump (D113 to D119)

### D113: Passivation (SiN) and polyimide
![cross-section](../figures/D/D113.svg)
- **Mask:** none.
- **What happens:** SiN and polyimide cover the backside metal.
- **Why:** Protection against moisture, ions, and mechanical damage; polyimide also cushions the bump stress.
- **How (typical):** PECVD SiN about 0.3 to 1 µm, photosensitive polyimide about 3 to 10 µm, cure at about 350 °C [Xiao].
- **Watch out:** Polyimide cure temperature and outgassing.
- **Q&A:**
    1. *Why is SiN the passivation material?* It is a dense barrier to moisture and mobile ions such as Na+.
    2. *What does polyimide add?* A soft stress buffer between the hard chip and the package, and protection during handling.

### D114: Pad opening
![cross-section](../figures/D/D114.svg)
- **Mask:** polyimide mask (photosensitive polyimide, not numbered).
- **What happens:** The polyimide is exposed and developed over the pad; the SiN is etched there.
- **Why:** Exposes the top backside metal at the bump site.
- **How (typical):** Photo-polyimide develop, then a SiN dry etch [Xiao].
- **Watch out:** Residues on the pad raise bump resistance.
- **Q&A:**
    1. *Why use photosensitive polyimide?* It is patterned like a resist, so no extra resist and etch are needed.
    2. *Why is the SiN opening etched after the polyimide is developed?* The developed polyimide is the etch mask for the SiN.

### D115: UBM and seed sputtering
![cross-section](../figures/D/D115.svg)
- **Mask:** none.
- **What happens:** Ti and Cu are sputtered over the wafer.
- **Why:** Under-bump metallization (UBM): adhesion and barrier (Ti), and a seed layer (Cu) for plating.
- **How (typical):** PVD Ti about 0.1 µm, Cu about 0.2 to 0.5 µm [Xiao].
- **Watch out:** Step coverage into the pad opening.
- **Q&A:**
    1. *Why is a seed layer needed?* Electroplating needs a continuous conducting surface to carry current to every bump.
    2. *Compare with the UBM of Flow C.* Flow C used Cr/Cu/Au under evaporated Pb-Sn; here Ti/Cu supports electroplated Cu pillars.

### D116: Mask 14 (bump): thick resist, exposure, development
![cross-section](../figures/D/D116.svg)
- **Mask:** Mask 14: opening at the bump site.
- **What happens:** A thick resist is coated, exposed, and developed, leaving an opening over the pad.
- **Why:** The resist is the mould for the plated pillar.
- **How (typical):** Thick spin-on or dry-film resist, tens of µm; broadband or i-line exposure [Xiao].
- **Watch out:** Sidewall angle of the thick resist sets the pillar shape.
- **Q&A:**
    1. *Why is the resist much thicker than in all other steps?* It must be taller than the pillar it moulds (tens of µm).
    2. *Why is cheap i-line lithography enough here?* Bump pitch is tens of µm.

### D117: Cu pillar and SnAg electroplating
![cross-section](../figures/D/D117.svg)
- **Mask:** none (resist from Mask 14).
- **What happens:** Cu is plated into the opening to form a pillar; a SnAg solder cap is plated on top.
- **Why:** Cu pillars allow finer pitch than solder balls (they do not spread when melted) and carry high current well.
- **How (typical):** Cu pillar about 20 to 50 µm tall, SnAg cap about 10 to 20 µm (lead-free, about 1.8 to 2.5 % Ag) [Xiao].
- **Watch out:** Plating uniformity across the wafer (coplanarity).
- **Q&A:**
    1. *Why is SnAg used instead of the Pb-Sn of Flow C?* RoHS rules restrict lead; SnAg is the standard lead-free solder.
    2. *Why does a Cu pillar allow a finer pitch than a solder ball?* The Cu does not melt in reflow; only the thin cap melts, so bumps do not spread and bridge.

### D118: Strip resist, etch seed, reflow
![cross-section](../figures/D/D118.svg)
- **Mask:** none.
- **What happens:** The resist is stripped, the Ti/Cu seed is etched outside the pillar, and the solder is reflowed into a rounded cap.
- **Why:** Isolates the bumps from each other and prepares the solder for flip-chip joining.
- **How (typical):** Resist strip; wet Cu and Ti etch; reflow at about 240 to 260 °C [Xiao].
- **Watch out:** Undercut of the seed under the pillar; intermetallic growth.
- **Q&A:**
    1. *Why must the seed be removed?* It shorts all bumps together.
    2. *What forms at the Cu/solder interface during reflow?* Cu-Sn intermetallics (Cu6Sn5, Cu3Sn).

### D119: Final cross-section with all layers labeled
![cross-section](../figures/D/D119.svg)
- **Mask:** none.
- **What happens:** The finished structure, upside down as processed: carrier wafer at the bottom, front-side signal wiring above it, the nanosheet transistors in the middle, and the backside power network and bump on top.
- **Why:** Summary of the flow.
- **How (typical):** In the package the chip is mounted with the bump side down onto the substrate, so power enters through the bumps into the backside grid and straight up into the sources [Intel; Yeap].
- **Watch out:** Heat now leaves through the thinned device side and the bonded carrier; thermal design changes with backside power.
- **Q&A:**
    1. *Trace the power path from bump to NMOS source.* Bump → UBM → BM1 → via → BM0 (VSS rail) → backside contact (W) → TiSi → n+ source epi.
    2. *Trace the output signal from the NMOS drain to M1.* Drain epi → TiSi → Co MD → W VD → M0 (output segment) → V0 → M1.
    3. *Name three things in this flow that did not exist in Flow C.* Nanosheets with inner spacers and BDI; replacement high-k metal gate; backside power with bonding and thinning. (Also: in-situ doped epi S/D, self-aligned contacts and gate contact over active, EUV.)
