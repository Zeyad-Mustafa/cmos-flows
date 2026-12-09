# Flow C: State-of-the-art CMOS of the 2000s (SOI, Co salicide, 5-level Cu/low-k, C4 bump)

**Era and scale.** 0.13 µm and below, 200 mm and 300 mm wafers. Silicon-on-insulator substrate made by SIMOX, STI etched down to the buried oxide, amorphous-silicon gate, CoSi2 salicide, tungsten contacts and tungsten local interconnect, five levels of copper in spin-on low-k dielectric (dual damascene) with SiC seal and etch-stop layers, nitride/PSG/nitride passivation, polyimide, and a lead-tin C4 solder bump for flip-chip packaging. Hong Xiao (2nd ed.) Ch. 14 describes this flow; every figure is redrawn from the `xsection` model.

**Step numbering.** The slide numbering is irregular (repeated, missing, and mislabelled numbers); this page keeps your step list exactly, including IDs such as C29a/C29b, C50/51 (file name `C50_51`), C163a/C164a/C163b/C164b and C178a/C179a/C178b/C179b. Masks after Mask 15 are not numbered on the slides; they carry a star in the figures (Mask 16* and up).

**Layout of every figure.** NMOS left, PMOS right, both on islands of thin silicon on the buried oxide (BOX), STI between them; a scribe-lane region at the far right holds the Mask 0 alignment mark. A tungsten local-interconnect strap joins the NMOS and PMOS drains across the middle STI; a poly line on the right STI represents the poly local interconnect. Copper 5 on the right is the bump pad. Vertical exaggeration ×3; thin films enlarged; the solder bump is drawn much smaller than a real C4 bump (about 100 µm).

**Numbers.** Every non-universal number is *typical* and given as a range [Xiao; Plummer; Campbell; Quirk; Wolf; Sze]. Reference list in [flow-A-locos.md](flow-A-locos.md). Unit processes: [docs/modules](modules/index.md). Masks: [masks.md](masks.md).

**Litho steps in this flow.** Flow C splits every lithography loop into four steps: PR coating and baking, Mask N (reticle loaded and aligned), alignment and exposure, PEB + development + inspection. The resist is a chemically amplified DUV resist (KrF 248 nm for most layers of the 0.13 µm node, ArF 193 nm for the most critical layers at the 90 nm node), so a post-exposure bake (PEB) is essential. Each step section explains what is specific to that particular loop.

---

## Part 1: SOI substrate by SIMOX (C1 to C6)

### C1: Bare P-wafer
![cross-section](../figures/C/C1.svg)
- **Mask:** none.
- **What happens:** The starting point: a polished p-type (100) single-crystal silicon wafer (200 or 300 mm). No layers yet.
- **Why:** SIMOX makes the SOI structure inside this wafer; the wafer quality (oxygen and carbon content, flatness, particles) sets the quality of the final top silicon.
- **How (typical):** Czochralski-grown, about 1 to 20 Ω·cm, 725 µm (200 mm) or 775 µm (300 mm) thick, edge-polished, with a notch instead of a flat on 300 mm [Xiao; Quirk].
- **Watch out:** Surface particles and COPs (crystal-originated pits) become defects in the SIMOX top layer.
- **Today (2020s):** Leading-edge logic (FinFET and nanosheet) uses bulk Si wafers; SOI survives as FD-SOI (22 and 28 nm class) and RF-SOI. See [D1](flow-D-gaa-backside.md#d1-bare-p-type-si-wafer-300-mm).
- **Q&A:**
    1. *Why do 300 mm wafers use a notch instead of a flat?* A flat wastes area and makes the wafer asymmetric for thermal processing; a small notch gives the orientation with minimal area loss.
    2. *Name two ways to make SOI wafers.* SIMOX (oxygen implantation and anneal, this flow) and wafer bonding with layer transfer, for example Smart Cut (hydrogen implant, bond, split). Bonded SOI became the dominant commercial method after about 2000.

### C2: High-current oxygen ion implantation (SIMOX)
![cross-section](../figures/C/C2.svg)
- **Mask:** none.
- **What happens:** A very high dose of oxygen ions is implanted over the whole wafer. The ions come to rest at a depth of a few hundred nanometres, forming an oxygen-rich silicon layer (Si + O); the surface layer above stays crystalline (damaged but not amorphous, because the wafer is hot).
- **Why:** The implanted oxygen becomes the buried oxide (BOX) after anneal. SIMOX = Separation by IMplantation of OXygen.
- **How (typical):** O+ at about 150 to 200 keV, dose about 1.5 to 2×10¹⁸ cm⁻² for standard SIMOX, or about 2 to 5×10¹⁷ cm⁻² for low-dose SIMOX (thinner BOX, followed by an internal oxidation step); wafer held at about 500 to 650 °C during implant so the top silicon recrystallizes continuously; dedicated high-current oxygen implanters; implant time of hours per batch [Plummer; Campbell; Wolf Vol. 3]. Sources differ in the quoted standard dose (1.4 to 2×10¹⁸ cm⁻²).
- **Watch out:** Threading dislocations in the top Si (density rises with dose), silicon islands inside the BOX, metal contamination from the implanter, very long implant time (cost).
- **Today (2020s):** SIMOX is almost gone; SOI wafers are now made by Smart Cut (H implant, bonding to a handle wafer, splitting).
- **Q&A:**
    1. *Why must the wafer be heated during the oxygen implant?* At room temperature such a high dose would amorphize the top silicon, which could not regrow as a perfect single crystal. At 500 to 650 °C damage anneals dynamically and the top layer stays crystalline.
    2. *Dose 1.8×10¹⁸ cm⁻²; SiO2 contains 4.4×10²² O atoms/cm³ (2.2×10²² molecules × 2). What BOX thickness results if all oxygen forms SiO2?* t = 1.8×10¹⁸ / 4.4×10²² = 4.1×10⁻⁵ cm ≈ 0.41 µm.
    3. *Compare this implant with a normal source/drain implant.* S/D: about 10¹⁵ cm⁻², seconds per wafer, room temperature. SIMOX: about 10¹⁸ cm⁻², about 1000 × more ions, hours, hot wafer, special implanter.

### C3: High-temperature anneal, buried SiO2 forms
![cross-section](../figures/C/C3.svg)
- **Mask:** none.
- **What happens:** A very high-temperature anneal makes the implanted oxygen precipitate into a continuous, sharp-edged buried SiO2 layer (BOX) and anneals the damage in the top silicon. Result: top Si / BOX / substrate.
- **Why:** Gives the SOI structure: every transistor will sit on an insulator, isolated from the substrate.
- **How (typical):** 1300 to 1350 °C, 4 to 6 hours, Ar or N2 with about 0.5 to 2 % O2; top Si about 50 to 200 nm and BOX about 80 to 400 nm after anneal [Plummer; Campbell; Wolf Vol. 3].
- **Watch out:** Slip lines from such high temperature (special wafer boats), BOX pinholes (shorts to the substrate), top-Si thickness variation.
- **Note on the slides:** the slide repeats the C2 title ("High-current oxygen ion implantation") for this step; the process here is the anneal.
- **Q&A:**
    1. *Why is 1300 °C needed?* Oxygen must diffuse and precipitate into a continuous layer, small precipitates must dissolve (Ostwald ripening), and the interfaces must become sharp; below about 1250 °C precipitates in the top Si remain.
    2. *Give three device advantages of SOI.* Lower junction capacitance (S/D sit on oxide), no latch-up (no PNPN path to the substrate), lower leakage and better radiation hardness; also no well-to-well isolation problems.
    3. *Give two disadvantages.* Floating-body effects in partially depleted SOI (kink, history effect), self-heating (BOX thermal conductivity about 1.4 W/m·K versus about 150 W/m·K for Si), and higher wafer cost.

### C4: Wafer clean
![cross-section](../figures/C/C4.svg)
- **Mask:** none.
- **What happens:** Wet clean before epitaxy. No change in the drawing.
- **Why:** The epitaxial layer copies the surface: any particle, metal, or oxide causes a stacking fault or a polycrystalline spot.
- **How (typical):** SC-1 / SC-2 / dilute HF, often followed by an in-situ H2 bake in the epi reactor (about 900 to 1100 °C) to remove the last native oxide [Xiao; Plummer].
- **Watch out:** Organic residue, HF-last surface recontaminating in air before loading.
- **Q&A:**
    1. *Why must the last step before epi be oxide-free?* Epitaxy needs direct contact between the growing film and the crystalline Si lattice; even 1 nm of oxide makes the film polycrystalline.
    2. *What is an in-situ H2 bake and why is it used before epi?* A short anneal in hydrogen in the epi reactor (about 900 to 1100 °C) that removes the last native oxide and adsorbed carbon, so the epi starts on a perfectly clean crystal.

### C5: Epitaxial silicon deposition
![cross-section](../figures/C/C5.svg)
- **Mask:** none.
- **What happens:** A thin layer of single-crystal Si grows on the SIMOX top silicon, thickening the device layer.
- **Why:** SIMOX top silicon is thin and contains residual defects; epi gives the exact device-layer thickness needed for partially depleted SOI transistors and a cleaner surface.
- **How (typical):** SiH2Cl2 or SiH4 in H2, about 900 to 1100 °C (lower temperatures to protect the BOX interface), tens to a few hundred nm [Plummer; Wolf].
- **Watch out:** Defects from the SIMOX layer propagate into the epi (threading dislocations), thickness control (directly sets device behaviour).
- **Today (2020s):** Epitaxy now grows the whole channel stack: Si/SiGe superlattices with three sheets about 5 nm thick, plus SiGe etch-stop layers. See [D3](flow-D-gaa-backside.md#d3-sige-etch-stop-layer-and-si-cap-epitaxy), [D5](flow-D-gaa-backside.md#d5-sisige-superlattice-epitaxy-three-channel-sheets).
- **Q&A:**
    1. *What is the difference between partially depleted (PD) and fully depleted (FD) SOI?* In PD-SOI the silicon film is thicker than the maximum depletion width, so a neutral floating body remains. In FD-SOI the film is so thin (typically below about 20 to 30 nm at these nodes) that it is fully depleted under the gate, which removes floating-body effects but needs extremely uniform film thickness.
    2. *Why must epi on SIMOX be grown at a moderate temperature?* High temperature can make oxygen and defects from the BOX region move and roughen the top-Si/BOX interface; lower temperatures also limit dopant redistribution.

### C6: Wafer clean
![cross-section](../figures/C/C6.svg)
- **Mask:** none.
- **What happens:** Post-epi clean. No change in the drawing.
- **Why:** Removes particles and any contamination from the epi reactor before the first thermal oxidation.
- **How (typical):** SC-1 / SC-2, sometimes with megasonics [Xiao].
- **Watch out:** SC-1 etches silicon slightly (about 0.1 to 1 nm per clean); on thin SOI films repeated cleans consume measurable device thickness.
- **Q&A:**
    1. *Why do cleans matter more for SOI than for bulk wafers?* The device layer is only tens to a few hundred nm thick; each clean and each oxidation removes silicon, so the cumulative loss changes transistor behaviour.
    2. *Which contaminant does SC-2 target, and why is it important before oxidation?* Metal ions (Fe, Cu, Ni, Na); they would be incorporated into the oxide or diffuse into silicon during the furnace step.

---

## Part 2: Alignment marks (C7 to C15)

### C7: Oxidation, screen oxide
![cross-section](../figures/C/C7.svg)
- **Mask:** none.
- **What happens:** A thin thermal oxide grows on the silicon.
- **Why:** Protects the surface during the Mask 0 resist steps and acts as a hard mask/etch stop for the mark etch (resist does not touch silicon directly).
- **How (typical):** Dry O2, 850 to 950 °C, about 10 to 20 nm [Xiao].
- **Watch out:** Silicon consumption in thin SOI films (0.44 × oxide thickness).
- **Q&A:**
    1. *How much SOI silicon does a 15 nm oxide consume?* 0.44 × 15 ≈ 6.6 nm.
    2. *Why is a screen oxide used even for the alignment-mark lithography?* Resist should not touch bare silicon (organic contamination), and the oxide serves as a hard mask and etch stop for the mark etch.

### C8: PR coating and baking
![cross-section](../figures/C/C8.svg)
- **Mask:** none.
- **What happens:** HMDS prime, spin-coat DUV resist, soft bake.
- **Why:** Resist for the very first pattern: the alignment marks.
- **How (typical):** Track system coupled to the scanner; chemically amplified resist about 0.4 to 0.8 µm; soft bake 90 to 110 °C, 60 s [Xiao; Quirk]. Mask 0 marks are large, so resolution is not critical here.
- **Watch out:** Airborne amine contamination poisons chemically amplified resist (T-topping); fabs filter amines in track and scanner air.
- **Q&A:**
    1. *What is T-topping?* Bases in the air (for example ammonia, NMP) neutralize the photo-acid near the resist surface, so the top stays insoluble and the developed line gets a "T" shaped cap.
    2. *Why are track and scanner linked (in-line) for chemically amplified resists?* The time between coat, exposure, and PEB must be short and constant; in-line processing avoids airborne amine contamination and delay effects.

### C9: Mask 0: alignment marks
![cross-section](../figures/C/C9.svg)
- **Mask:** Mask 0, alignment marks ("zero layer"). Dark field: clear openings only at the mark positions in the scribe lane.
- **What happens:** The reticle is loaded and pre-aligned to the wafer notch. No layer change.
- **Why:** Prints marks that every later mask aligns to. In Flow A and B the first device mask also served as alignment layer; here the marks are made separately because the STI CMP and many films would degrade marks printed in the device layers.
- **How (typical):** Scanner global alignment to the notch and wafer edge; the marks are gratings or boxes of tens of µm in the scribe lanes [Xiao; Quirk].
- **Watch out:** Marks placed too close to dies; mark damage in later CMP.
- **Q&A:**
    1. *Why do zero-layer marks improve overlay compared with marks made by the active-area mask?* They are etched into silicon with optimal depth and contrast and stay unchanged by STI CMP; all layers align to one common reference, avoiding accumulated alignment errors.
    2. *What would happen to the marks if they were printed with the STI layer instead?* STI etch, oxide fill, and CMP would partly fill and flatten them, reducing contrast and causing alignment errors on all later layers.

### C10: Exposure
![cross-section](../figures/C/C10.svg)
- **Mask:** Mask 0 (dark field).
- **What happens:** DUV light exposes the resist only at the mark openings; photo-acid forms in the exposed resist.
- **Why:** Latent image of the marks.
- **How (typical):** KrF scanner (248 nm), step-and-scan, dose about 20 to 40 mJ/cm² [Xiao; Quirk].
- **Watch out:** Dose and focus are uncritical for large marks, but the marks must print the same on every field.
- **Today (2020s):** Critical layers use EUV (13.5 nm) or ArF immersion with multiple patterning; KrF and dry ArF only print relaxed layers. See [D19](flow-D-gaa-backside.md#d19-mask-2-dummy-gate-resist-coat-and-euv-exposure).
- **Q&A:**
    1. *What is the difference between a stepper and a scanner?* A stepper exposes the whole field at once; a scanner exposes a slit and moves reticle and wafer synchronously, so the lens only needs a narrow field of high quality and the field can be larger.
    2. *Why does the zero layer not need the newest scanner?* The marks are large and only their placement matters; any scanner with good overlay can print them.

### C11: PEB, development, inspection
![cross-section](../figures/C/C11.svg)
- **Mask:** none (pattern from Mask 0).
- **What happens:** Post-exposure bake lets the photo-acid deprotect the resist; development removes the exposed resist at the marks; inspection checks the pattern.
- **Why:** Opens the mark windows for the etch.
- **How (typical):** PEB 100 to 130 °C, 60 to 90 s (time and temperature tightly controlled because acid diffusion sets the linewidth); TMAH 2.38 %, 30 to 60 s [Xiao; Quirk].
- **Watch out:** PEB temperature non-uniformity changes linewidth; delay between exposure and PEB lets the acid diffuse or be neutralized.
- **Q&A:**
    1. *Why is the delay between exposure and PEB controlled?* The photo-acid can diffuse and react with airborne bases during the delay, which changes the image (linewidth drift, T-topping).
    2. *What does PEB do in a chemically amplified resist?* It provides heat for the photo-acid to catalyse deprotection of the polymer; without PEB the exposed resist would not dissolve.

### C12: Etch oxide, etch silicon (marks)
![cross-section](../figures/C/C12.svg)
- **Mask:** none (resist from Mask 0).
- **What happens:** The screen oxide is etched in the openings, then a short silicon etch makes shallow recesses: the alignment marks.
- **Why:** A step height gives optical contrast for the alignment sensors of all later exposures.
- **How (typical):** Fluorocarbon oxide etch, then Cl2/HBr silicon etch; mark depth about 100 to 150 nm (optimized for the alignment wavelength) [Xiao].
- **Watch out:** Mark depth outside the optimum gives weak alignment signal; asymmetric marks after later depositions shift alignment.
- **Q&A:**
    1. *Why does mark depth matter optically?* Alignment sensors detect diffraction or interference from the mark; the signal depends on the phase difference 2·n·d/λ between mark top and bottom, which is optimal for certain depths.
    2. *Why is the screen oxide etched before the silicon?* The silicon etch chemistry (Cl2/HBr) etches oxide slowly; the oxide in the openings must be cleared first or the Si etch would not start evenly.

### C13: Strip PR
![cross-section](../figures/C/C13.svg)
- **Mask:** none.
- **What happens:** Resist removed; screen oxide remains outside the marks.
- **Why:** Clean wafer for the STI module.
- **How (typical):** O2 plasma ash + SC-1/piranha (front end, no metal) [Xiao].
- **Watch out:** Residues in the mark recesses.
- **Q&A:**
    1. *Why can the full wet clean (piranha) still be used here but not in the Cu back end?* Piranha oxidizes and dissolves copper; in the front end only Si and dielectrics are exposed.
    2. *Why is a wet clean added after the ash here?* Ash leaves inorganic residues and etch polymer in the mark recesses; SC-1 or piranha removes them before the furnace steps.

### C14: Strip screen oxide
![cross-section](../figures/C/C14.svg)
- **Mask:** none.
- **What happens:** HF removes the screen oxide everywhere.
- **Why:** The STI pad oxide must be grown fresh on clean silicon.
- **How (typical):** Dilute HF, timed with small over-etch [Xiao].
- **Watch out:** None specific; the marks stay as Si recesses.
- **Q&A:**
    1. *Does the HF strip affect the marks?* No; HF etches oxide, not silicon, so the mark depth in silicon is preserved.
    2. *Why strip the screen oxide instead of reusing it as pad oxide?* It has been through resist, etch, and strip steps and may contain damage and contamination; a fresh pad oxide has controlled thickness and quality.

### C15: Wafer clean
![cross-section](../figures/C/C15.svg)
- **Mask:** none.
- **What happens:** Pre-oxidation clean. No change in the drawing.
- **Why:** Contamination-free surface before the pad oxidation (a furnace step).
- **How (typical):** SC-1 / SC-2 / HF-last [Xiao].
- **Watch out:** As C6.
- **Q&A:**
    1. *Why is a clean scheduled before every furnace step?* High temperature drives metallic contamination into the silicon or oxide, where it becomes permanent.
    2. *How do cleans before oxidation affect gate-oxide quality later?* Metal and organic contamination left now can be trapped at interfaces and diffuse; each clean keeps the starting surface defect-free.

---

## Part 3: Shallow trench isolation down to the BOX (C16 to C31)

### C16: Oxidation, pad oxide
![cross-section](../figures/C/C16.svg)
- **Mask:** none.
- **What happens:** Thin thermal pad oxide on the silicon.
- **Why:** Stress buffer under the nitride and etch stop for the later nitride strip (as in Flow B).
- **How (typical):** Dry O2, about 10 to 15 nm [Xiao; Wolf].
- **Watch out:** Silicon consumption in the thin SOI film.
- **Q&A:**
    1. *Why is the pad oxide thinner in Flow C than in Flow A?* No LOCOS: no bird's beak to limit, but stress still needs a buffer; a thin oxide keeps silicon loss and lateral undercut small.
    2. *Why is a thin pad oxide preferred on SOI?* Each nanometre of oxide consumes 0.44 nm of the thin silicon film, and lateral oxidation under the nitride is smaller with a thin pad.

### C17: LPCVD silicon nitride
![cross-section](../figures/C/C17.svg)
- **Mask:** none.
- **What happens:** Nitride deposited on the pad oxide.
- **Why:** Hard mask for the silicon etch and stop layer for STI CMP.
- **How (typical):** LPCVD SiH2Cl2 + NH3, 700 to 800 °C, about 100 to 150 nm [Xiao].
- **Watch out:** Thickness uniformity (sets STI step height).
- **Q&A:**
    1. *Name the two jobs of this nitride.* Hard mask for the trench etch (C24) and polish stop for the oxide CMP (C28).
    2. *Why is LPCVD used for this nitride rather than PECVD?* LPCVD nitride is denser, more uniform, and nearly hydrogen-free, so its CMP and etch behaviour is stable; temperature is not yet a limit in the front end.

### C18: PR coating and baking
![cross-section](../figures/C/C18.svg)
- **Mask:** none.
- **What happens:** BARC and DUV resist coated on the nitride.
- **Why:** The STI mask is a critical layer (active-area width and spacing).
- **How (typical):** Organic BARC about 50 to 80 nm, resist about 0.3 to 0.5 µm [Xiao; Quirk].
- **Watch out:** Nitride reflects; without BARC, standing waves and CD swing.
- **Q&A:**
    1. *What does a BARC do?* It absorbs light that passes the resist so that little is reflected back from the substrate, suppressing standing waves and reflective notching.
    2. *Why is a BARC especially needed over nitride?* Nitride on silicon gives high reflectivity and strong standing waves; BARC absorbs the reflected light to keep the STI CD uniform.

### C19: Mask 1: STI
![cross-section](../figures/C/C19.svg)
- **Mask:** Mask 1, STI (active area). Clear field: chrome over active areas (including the scribe-lane mark area).
- **What happens:** Reticle loaded and aligned to the Mask 0 marks.
- **Why:** Defines all active islands.
- **How (typical):** Alignment to zero-layer marks; overlay tolerance tens of nm [Xiao].
- **Watch out:** Overlay to marks; reticle defects.
- **Today (2020s):** Active regions are fins or sheet stacks printed as lines by SAQP or EUV, then cut by an active mask. See [D7](flow-D-gaa-backside.md#d7-mask-1-fin-and-active-resist-coat-and-exposure).
- **Q&A:**
    1. *Why is the mark area covered (active) on this mask?* If it were a trench region, the STI etch and CMP would destroy the marks.
    2. *Which marks does Mask 1 align to, and what is the benefit?* The Mask 0 zero-layer marks; all critical layers then share one reference, avoiding error accumulation through a chain of alignments.

### C20: Alignment and exposure
![cross-section](../figures/C/C20.svg)
- **Mask:** Mask 1.
- **What happens:** Resist exposed outside the active islands.
- **Why:** Latent image of the trenches.
- **How (typical):** KrF (or ArF) scanner, NA 0.6 to 0.75, OPC on the reticle [Xiao; Quirk].
- **Watch out:** Corner rounding of small islands; CD of narrow trenches.
- **Q&A:**
    1. *What is OPC?* Optical proximity correction: the reticle pattern is pre-distorted (serifs, biases) so that the printed shape matches the design despite diffraction.
    2. *What limits the minimum active-island spacing printed here?* Resolution and CD control of the scanner and the STI fill capability (narrow trenches must still be voidlessly filled).

### C21: PEB, development, inspection
![cross-section](../figures/C/C21.svg)
- **Mask:** none (pattern from Mask 1).
- **What happens:** Resist remains over active islands; trench areas open.
- **Why:** Etch mask for the nitride.
- **How (typical):** PEB, TMAH, CD-SEM and overlay measurement [Xiao].
- **Watch out:** CD and overlay out of specification: rework before etch.
- **Q&A:**
    1. *Which two measurements decide rework after development?* Critical dimension (CD-SEM) and overlay (box-in-box or grating targets).
    2. *Why is overlay measured after development and not after etch?* After development the wafer can still be reworked; after etch the pattern is permanent.

### C22: Etch nitride and pad oxide
![cross-section](../figures/C/C22.svg)
- **Mask:** none (resist from Mask 1).
- **What happens:** Nitride and pad oxide etched in the openings, stopping on silicon.
- **Why:** Transfers the pattern into the nitride hard mask.
- **How (typical):** CF4/CHF3/Ar plasma [Xiao].
- **Watch out:** Silicon loss, CD change.
- **Q&A:**
    1. *Why separate the nitride etch from the Si etch?* Different chemistry and endpoint; and here the resist is removed between them (C23) so that the silicon etch uses only the nitride hard mask.
    2. *What is the endpoint signal for the nitride/pad-oxide etch?* Optical emission of etch products (for example CN or SiF) dropping when silicon is reached.

### C23: Strip PR (nitride becomes the hard mask)
![cross-section](../figures/C/C23.svg)
- **Mask:** none.
- **What happens:** Resist stripped; the patterned nitride now masks the silicon etch.
- **Why:** Resist polymer would contaminate the silicon trench etch and change its profile; a hard mask gives cleaner, more reproducible trench profiles (contrast with Flow B, where the resist may stay).
- **How (typical):** O2 ash + SC-1 [Xiao].
- **Watch out:** Nitride corner rounding during the strip.
- **Q&A:**
    1. *Give one advantage and one disadvantage of a hard-mask silicon etch.* Advantage: no resist polymer, better profile and CD control. Disadvantage: the nitride CD after etch must already be on target; no resist to trim.
    2. *What happens to resist-free hard-mask etch selectivity compared with resist masks?* Selectivity is usually higher and profiles cleaner, because no resist-derived carbon polymer changes the plasma chemistry.

### C24: Etch silicon (down to buried oxide)
![cross-section](../figures/C/C24.svg)
- **Mask:** none (nitride hard mask).
- **What happens:** The silicon etch cuts completely through the thin SOI film and stops on the BOX. Each active area becomes an isolated silicon island.
- **Why:** Full dielectric isolation: oxide below (BOX) and oxide around (STI).
- **How (typical):** Cl2/HBr/O2 high-density plasma; BOX acts as natural stop (high Si:SiO2 selectivity) [Xiao; Plummer].
- **Watch out:** Notching at the Si/BOX interface (charging), BOX loss, sidewall roughness.
- **Today (2020s):** The etch cuts through a Si/SiGe stack with vertical walls and goes into the bulk substrate. See [D9](flow-D-gaa-backside.md#d9-fin-etch-hard-mask-stack-and-substrate).
- **Q&A:**
    1. *Why is a trench depth endpoint easier in SOI than in bulk?* The etch reaches the BOX and stops there, so trench depth equals the film thickness; in bulk it is a timed etch.
    2. *Why is there no well-to-well latch-up path in SOI?* The islands are fully surrounded by oxide; no PNPN path through the substrate exists.

### C25: Wafer clean
![cross-section](../figures/C/C25.svg)
- **Mask:** none.
- **What happens:** Post-etch clean of polymer and damage. No change in the drawing.
- **Why:** Clean trench walls before liner oxidation.
- **How (typical):** Dilute HF + SC-1 [Xiao].
- **Watch out:** HF undercut of the pad oxide under the nitride.
- **Q&A:**
    1. *Why must etch polymer be removed before oxidation?* Carbon and fluorine in the residue would be built into the liner oxide, giving interface traps and leakage.
    2. *Why is dilute HF used in this clean, and what is the risk?* It removes damaged native oxide and fluorocarbon residue from the trench walls; it also undercuts the pad oxide beneath the nitride edge.

### C26: Oxidation, barrier (liner) oxide
![cross-section](../figures/C/C26.svg)
- **Mask:** none.
- **What happens:** Thin thermal oxide grows on the silicon trench walls; nitride protects the island tops.
- **Why:** Repairs etch damage, rounds island corners, gives a good Si/SiO2 interface along the island edges, and blocks impurities from the HDP oxide.
- **How (typical):** Dry O2, about 1000 to 1100 °C, 10 to 20 nm [Xiao; Wolf].
- **Watch out:** Oxidation under the island from the BOX side (oxidant diffuses along the BOX interface and bends the thin film: "BOX encroachment").
- **Q&A:**
    1. *Why is the liner called a "barrier" oxide in this flow?* It separates the island edge from the CVD fill and blocks contaminants and charge in the fill oxide from reaching the device edge.
    2. *Why must the liner be thin in SOI?* Thick oxidation consumes silicon at the island edges and oxidant creeping along the BOX lifts and bends the thin film.

### C27: HDP-CVD USG
![cross-section](../figures/C/C27.svg)
- **Mask:** none.
- **What happens:** HDP oxide fills the trenches and covers the nitride.
- **Why:** Insulating fill; bottom-up HDP fill avoids voids.
- **How (typical):** SiH4/O2/Ar (or He/H2 for narrow gaps), deposition/sputter ratio about 3 to 6; anneal to densify [Xiao; Wolf].
- **Watch out:** Voids in narrow trenches, plasma charging damage, nitride corner clipping.
- **Today (2020s):** HDP-CVD cannot fill the narrow trenches between fins; flowable CVD oxide with a steam anneal is used. See [D12](flow-D-gaa-backside.md#d12-sti-fill-flowable-cvd-oxide-and-anneal).
- **Q&A:**
    1. *Why is HDP-CVD preferred over PECVD for STI fill?* PECVD forms overhangs and voids; HDP combines deposition with sputtering, keeping the trench open until it fills from the bottom.
    2. *Why is a densification anneal done after HDP deposition?* It makes the fill oxide etch like thermal oxide, so later HF cleans recess the STI less (fewer divots).

### C28: CMP USG
![cross-section](../figures/C/C28.svg)
- **Mask:** none.
- **What happens:** Oxide CMP down to the nitride.
- **Why:** Global planarization; oxide remains only in trenches.
- **How (typical):** High-selectivity ceria slurry (oxide:nitride above about 30), endpoint detection; dummy fill in the layout [Xiao; Campbell].
- **Watch out:** Dishing in wide trenches, nitride erosion, oxide residues on nitride.
- **Q&A:**
    1. *Why do high-selectivity ceria slurries reduce pattern dependence?* Once the nitride is exposed, polishing practically stops there, so dense and sparse regions both end at the nitride level.
    2. *What happens if CMP stops too early (oxide residue on nitride)?* The hot phosphoric acid cannot reach the nitride under the residue; nitride remains and blocks later oxidation and implants in that area.

### C29a: Strip nitride
![cross-section](../figures/C/C29a.svg)
- **Mask:** none.
- **What happens:** Hot phosphoric acid removes the nitride; pad oxide and STI oxide remain.
- **Why:** Opens the active islands.
- **How (typical):** H3PO4 about 150 to 165 °C, selectivity nitride:oxide about 40 [Xiao].
- **Watch out:** Oxide residue on nitride blocks the strip locally.
- **Note on the slides:** this and the next step are both numbered 29 on the slides.
- **Q&A:**
    1. *Why can hot phosphoric acid strip nitride without removing the STI?* Its etch rate for nitride is roughly 40 × higher than for oxide at about 160 °C.
    2. *Why is a short HF dip used before the hot phosphoric acid?* A thin oxidized skin on the nitride (from CMP and cleans) etches very slowly in H3PO4; HF removes it so the strip starts uniformly.

### C29b: Strip pad oxide
![cross-section](../figures/C/C29b.svg)
- **Mask:** none.
- **What happens:** HF removes the pad oxide; the STI oxide loses some thickness too.
- **Why:** Bare silicon islands for the sacrificial oxidation.
- **How (typical):** Dilute HF, timed [Xiao].
- **Watch out:** Divots at the STI edge (see Flow B, B12).
- **Q&A:**
    1. *How do divots affect SOI transistors?* The gate wraps around the exposed island corner, which turns on earlier (corner device) and degrades the subthreshold slope.
    2. *How does the STI step height change in this step?* HF removes the pad oxide and also thins the STI top, so the STI height above silicon decreases by about the pad-oxide thickness plus over-etch.

### C30: Wafer clean
![cross-section](../figures/C/C30.svg)
- **Mask:** none.
- **What happens:** Pre-oxidation clean. No drawing change.
- **Why:** Before the sacrificial oxidation furnace.
- **How (typical):** SC-1 / SC-2 [Xiao].
- **Watch out:** Silicon loss from SC-1.
- **Q&A:**
    1. *Estimate Si loss from 10 SC-1 cleans at 0.3 nm each.* About 3 nm, significant compared with a 50 nm SOI film.
    2. *Why is this clean done just before a thermal step?* Any contamination present during oxidation is incorporated permanently into the oxide or silicon.

### C31: Oxidation, sacrificial oxide
![cross-section](../figures/C/C31.svg)
- **Mask:** none.
- **What happens:** Thin oxide grows on the islands.
- **Why:** Consumes damaged/contaminated silicon from the STI process and serves as screen oxide for the well and VT implants that follow.
- **How (typical):** Dry O2, about 10 to 20 nm [Xiao].
- **Watch out:** Thickness enters the implant range.
- **Note on the slides:** the slide spells it "Sactificial"; the step is sacrificial oxidation.
- **Q&A:**
    1. *This oxide has two jobs. Name them.* Remove the damaged surface (it is stripped later, C46) and act as implant screen against channeling and contamination.
    2. *How much silicon does a 15 nm sacrificial oxide consume?* About 0.44 × 15 = 6.6 nm.

---

## Part 4: Wells and threshold adjustment (C32 to C47)

### C32: PR coating and baking
![cross-section](../figures/C/C32.svg)
- **Mask:** none.
- **What happens:** Resist coated for the N-well implant.
- **Why:** Implant mask.
- **How (typical):** DUV or i-line resist, thick enough for the well energy (in SOI the wells are shallow, so the resist can be thinner than in bulk) [Xiao].
- **Watch out:** Resist must stop the ions everywhere.
- **Q&A:**
    1. *Why are wells much shallower in SOI than in bulk?* The silicon film is only tens to a few hundred nm thick; the well only needs to dope that film.
    2. *Can the resist for this well implant be thinner than in Flow B? Why?* Yes; SOI wells only need low-energy implants into a thin film, so the ions are stopped by a thinner resist.

### C33: Mask 2: N-well
![cross-section](../figures/C/C33.svg)
- **Mask:** Mask 2, N-well. Dark field: clear over the PMOS island.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects the PMOS islands.
- **How (typical):** Non-critical overlay (edges on STI) [Xiao].
- **Watch out:** Edge must land on STI.
- **Q&A:**
    1. *In SOI, do N-well and P-well need spacing rules for isolation like in bulk?* Much less: islands are already isolated by STI and BOX, so the well boundary only needs to fall on STI.
    2. *Why does Mask 2 cover the scribe lane?* The scribe area (with the alignment marks) does not need well doping, and implanting it serves no purpose; the mask simply opens only the PMOS islands.

### C34: Alignment and exposure
![cross-section](../figures/C/C34.svg)
- **Mask:** Mask 2.
- **What happens:** Resist over the PMOS region exposed.
- **Why:** Latent image of the N-well window.
- **How (typical):** As C20 but non-critical [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *Could an older i-line tool expose this layer?* Yes; implant masks are non-critical, and fabs use cheaper tools (mix-and-match lithography).
    2. *Why is a well layer exposed with relaxed dose and focus control?* Its window edges lie on STI; small CD errors do not affect any device.

### C35: PEB, development, inspection
![cross-section](../figures/C/C35.svg)
- **Mask:** none (pattern from Mask 2).
- **What happens:** PMOS island uncovered.
- **Why:** Implant mask ready.
- **How (typical):** PEB, TMAH, inspection [Xiao].
- **Watch out:** Resist residues in the window.
- **Q&A:**
    1. *Why is inspection less strict here than after the STI mask?* The window size is not critical; only full clearing and placement on STI matter.
    2. *What is checked after development of an implant layer?* Full clearing of the window and coarse overlay; a missing window or residue would cause a wrong well.

### C36: N-well implantation (P+)
![cross-section](../figures/C/C36.svg)
- **Mask:** none (resist from Mask 2).
- **What happens:** Phosphorus ions (written "P+" for the singly charged phosphorus ion, not "p-plus doping") dope the PMOS island n-type.
- **Why:** Body doping of the PMOS; sets punch-through and VT together with the next implant.
- **How (typical):** P+ about 10¹² to 10¹³ cm⁻², energy chosen so the peak lies within the film (tens of keV for thin SOI) [Xiao; Plummer].
- **Watch out:** Implant tail into the BOX (lost dose); charge trapped in the BOX.
- **Q&A:**
    1. *In "P+" and "B+", what does the "+" mean?* The ion charge state (singly ionized phosphorus or boron), not a heavy doping level.
    2. *Why is the phosphorus energy chosen so the peak lies inside the silicon film?* Ions that stop in the BOX are lost for doping and can create trapped charge in the oxide.

### C37: PMOS VT adjust implantation (B+)
![cross-section](../figures/C/C37.svg)
- **Mask:** none (same resist as C36).
- **What happens:** A shallow, low-dose boron implant into the top of the PMOS island, using the same resist as the N-well implant (no extra mask).
- **Why:** Fine-tunes the PMOS threshold voltage.
- **How (typical):** B+ or BF2+ at low energy, about 10¹² cm⁻² range [Xiao].
- **Watch out:** As discussed in Flow B (B14): boron into an n-type body makes VT less negative (|VT| smaller). That is the right direction for an n+ poly gate on PMOS; for a p+ PMOS gate (dual poly, usual at 0.13 µm) the standard adjust would be n-type (As/P) to make VT more negative, unless the body doping is high and the adjust is used for a low-VT device. Sources and fabs differ; state your assumption in an exam.
- **Today (2020s):** Nanosheet channels are undoped; VT is set by work-function metals and dipole layers, not by implants. See [D54](flow-D-gaa-backside.md#d54-interfacial-oxide-and-hfo2-ald), [D55](flow-D-gaa-backside.md#d55-p-work-function-metal-tin-ald), [D59](flow-D-gaa-backside.md#d59-n-work-function-metal-tialc-tin-ald).
- **Q&A:**
    1. *Why can the N-well and PMOS VT implants share one resist mask?* Both go into exactly the same region (all PMOS islands), only at different energies and doses.
    2. *Boron 2×10¹² cm⁻² into a PMOS channel with Cox = 1.5×10⁻⁶ F/cm² (about 2.3 nm oxide). ΔVT?* ΔVT = qQ/Cox = 1.6×10⁻¹⁹ × 2×10¹² / 1.5×10⁻⁶ ≈ +0.21 V (toward positive, |VT| smaller).

### C38: Strip PR
![cross-section](../figures/C/C38.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** Prepare for the P-well masking.
- **How (typical):** O2 ash + SC-1/piranha [Xiao].
- **Watch out:** Implanted resist crust.
- **Q&A:**
    1. *Is resist popping a large risk here?* Less than after S/D implants, because the well and VT doses are low (10¹² to 10¹³ cm⁻²).
    2. *Why is this strip easier than the strip after the S/D implants?* The well and VT doses are low (10¹² to 10¹³ cm⁻²), so the resist hardly hardens or crusts.

### C39: PR coating and baking
![cross-section](../figures/C/C39.svg)
- **Mask:** none.
- **What happens:** New resist for the P-well loop.
- **Why:** Implant mask for the NMOS islands.
- **How (typical):** As C32 [Xiao].
- **Watch out:** As C32.
- **Q&A:**
    1. *Why not reuse the N-well resist with inverted tone?* A positive resist cannot be re-exposed to invert its pattern after development and implant; a new coat is needed.
    2. *Which region must this resist cover?* The PMOS (N-well) islands, so the P-well and NMOS VT implants do not reach them.

### C40: Mask 3: P-well
![cross-section](../figures/C/C40.svg)
- **Mask:** Mask 3, P-well. Dark field: clear over the NMOS island.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects the NMOS islands.
- **How (typical):** As C33 [Xiao].
- **Watch out:** As C33.
- **Q&A:**
    1. *How do Masks 2 and 3 relate?* Their clear areas are complementary over the device region (and both cover the scribe lane).
    2. *What happens at the boundary between the N-well and P-well regions in SOI?* Nothing critical: the boundary lies on STI that reaches down to the BOX, so the wells do not touch.

### C41: Alignment and exposure
![cross-section](../figures/C/C41.svg)
- **Mask:** Mask 3.
- **What happens:** Resist over the NMOS region exposed.
- **Why:** Latent image of the P-well window.
- **How (typical):** As C34 [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *Name one reason to expose non-critical layers on separate, cheaper tools.* Scanner time on the newest tool is the most expensive resource in the fab; non-critical layers do not need its resolution.
    2. *Could Mask 3 be the same reticle as Mask 2 with opposite resist?* Only with a negative-tone resist; fabs keep one resist tone and use two reticles.

### C42: PEB, development, inspection
![cross-section](../figures/C/C42.svg)
- **Mask:** none (pattern from Mask 3).
- **What happens:** NMOS island uncovered.
- **Why:** Implant mask ready.
- **How (typical):** As C35 [Xiao].
- **Watch out:** As C35.
- **Q&A:**
    1. *What happens if a resist residue remains on part of the NMOS island?* That part gets less P-well and VT dose: its VT is lower and leakage higher.
    2. *Why is the P-well dose sensitive to resist residue?* Residue absorbs part of the low-energy boron dose; a lighter P-well lowers NMOS VT and increases leakage.

### C43: P-well implantation (B+)
![cross-section](../figures/C/C43.svg)
- **Mask:** none (resist from Mask 3).
- **What happens:** Boron dopes the NMOS island p-type.
- **Why:** NMOS body doping (punch-through, VT).
- **How (typical):** B+ about 10¹² to 10¹³ cm⁻², energy for a peak inside the film [Xiao; Plummer].
- **Watch out:** Boron segregation into oxides (STI, BOX) during later anneals lowers the body doping at the island edges and bottom.
- **Q&A:**
    1. *Why does boron deplete near an oxide interface while phosphorus piles up?* The segregation coefficient: boron prefers SiO2 (k < 1), so it is taken up by the oxide; phosphorus is rejected by the oxide and piles up in the silicon.
    2. *Why is boron depleted near the STI and BOX interfaces after anneals?* Boron segregates into SiO2 (segregation coefficient below 1), so the silicon next to an oxide loses boron.

### C44: NMOS VT adjust implantation (P+)
![cross-section](../figures/C/C44.svg)
- **Mask:** none (same resist as C43).
- **What happens:** A shallow phosphorus implant into the top of the NMOS island, as given on the slide.
- **Why:** Fine-tunes the NMOS threshold. Phosphorus (donors) in a p-type body lowers VT. This is used when the well implant leaves the surface too highly doped (VT too high) or for low-VT transistors. The more common NMOS adjust raises VT with boron (or indium at these nodes). Your slide and Flow B's slide show the same choice; state the direction of the VT shift with your reasoning.
- **How (typical):** Low energy, about 10¹¹ to 10¹² cm⁻² [Xiao]. Reference values for the alternative (B/BF2/In VT implants) are in Flow B, B13.
- **Watch out:** Over-compensation turns the NMOS into a depletion-mode device (normally on).
- **Today (2020s):** As for C37: no VT implant in a nanosheet transistor. See [D54](flow-D-gaa-backside.md#d54-interfacial-oxide-and-hfo2-ald), [D59](flow-D-gaa-backside.md#d59-n-work-function-metal-tialc-tin-ald).
- **Q&A:**
    1. *Phosphorus 1×10¹² cm⁻² into the NMOS channel, Cox = 1.5×10⁻⁶ F/cm². ΔVT?* −1.6×10⁻¹⁹ × 1×10¹² / 1.5×10⁻⁶ ≈ −0.11 V.
    2. *Which dopant would you use to raise NMOS VT, and why is indium used at 0.13 µm?* Boron, or indium: indium is heavy and diffuses slowly, giving a steep retrograde channel profile that survives the thermal budget.

### C45: Strip PR
![cross-section](../figures/C/C45.svg)
- **Mask:** none.
- **What happens:** Resist removed; wells and VT implants are in place (activated in later anneals).
- **Why:** Prepare for the gate module.
- **How (typical):** O2 ash + wet clean [Xiao].
- **Watch out:** Residues before the gate module are fatal for gate-oxide quality.
- **Q&A:**
    1. *Why is no separate well drive-in shown in this flow?* Thin SOI films and retrograde, low-energy implants need only activation, which the later S/D anneals provide; a long drive-in would broaden the VT profiles.
    2. *What residue risk follows an implant strip just before the gate module?* Any organic or metallic residue would degrade the 2 nm gate oxide; cleans are therefore especially thorough here.

### C46: Strip sacrificial oxide
![cross-section](../figures/C/C46.svg)
- **Mask:** none.
- **What happens:** HF removes the sacrificial oxide; the STI top is recessed slightly.
- **Why:** Leaves fresh silicon for the gate oxide; removes the implant-damaged screen.
- **How (typical):** Dilute HF, timed [Xiao].
- **Watch out:** STI recess and divot; queue time to gate oxidation.
- **Q&A:**
    1. *Why must the HF time be tightly controlled here?* Over-etch recesses the STI below the silicon corner (divot), which causes corner devices and gate-oxide thinning.
    2. *Why is the sacrificial oxide strip followed immediately by the pre-gate clean?* Bare silicon must be kept clean and free of native oxide regrowth until gate oxidation; queue times are strictly limited.

### C47: Wafer clean
![cross-section](../figures/C/C47.svg)
- **Mask:** none.
- **What happens:** Pre-gate clean. No drawing change.
- **Why:** The most critical clean of the flow: the gate oxide is only about 2 nm thick.
- **How (typical):** SC-1 / SC-2 / HF-last, sometimes with an ozone-water final step for a controlled chemical oxide; strict queue time [Xiao; Plummer].
- **Watch out:** Metal contamination (even 10¹⁰ atoms/cm² degrades 2 nm oxides), surface micro-roughness.
- **Q&A:**
    1. *Why is surface roughness critical for a 2 nm gate oxide?* A roughness of a few tenths of a nanometre is a significant fraction of the thickness; local thinning raises tunneling current and lowers breakdown charge.
    2. *Why might an ozonated-water final rinse be used?* It grows a thin, clean chemical oxide that protects the surface and gives a reproducible starting interface for the gate oxide.

---

## Part 5: Gate (C48 to C59)

### C48: Gate oxidation
![cross-section](../figures/C/C48.svg)
- **Mask:** none.
- **What happens:** An ultra-thin oxide (often nitrided) grows on the silicon islands.
- **Why:** Gate dielectric. Thin oxide gives high Cox and drive current, but direct tunneling leakage rises exponentially as it thins.
- **How (typical):** About 1.5 to 2.5 nm at 0.13 µm (1.2 nm at 90 nm); RTO or furnace in O2/N2O/NO, or plasma nitridation of a thermal oxide (SiON) [Xiao; Plummer; Sze].
- **Watch out:** Tunneling leakage, boron penetration from p+ poly, thickness control at the angstrom level, corner thinning at STI.
- **Today (2020s):** SiO2/SiON was replaced by an interfacial oxide plus ALD HfO2 (EOT below about 1 nm), deposited late in a gate-last flow. See [D54](flow-D-gaa-backside.md#d54-interfacial-oxide-and-hfo2-ald).
- **Q&A:**
    1. *Why add nitrogen to the gate oxide at this node?* It raises the dielectric constant slightly, blocks boron diffusion from the p+ gate, and improves reliability; it delays the need for high-k dielectrics.
    2. *Cox for an equivalent oxide thickness of 2 nm?* 3.9 × 8.85×10⁻¹⁴ / 2×10⁻⁷ = 1.73×10⁻⁶ F/cm².
    3. *Why did the industry finally replace SiO2 by high-k dielectrics (see today.md)?* Below about 1.2 nm the tunneling current density reaches about 100 A/cm² or more, unacceptable for standby power.

### C49: LPCVD amorphous silicon
![cross-section](../figures/C/C49.svg)
- **Mask:** none.
- **What happens:** A conformal amorphous silicon (a-Si) film is deposited instead of polysilicon.
- **Why a-Si instead of poly:**
    - deposited below about 580 °C, the film has no grains and a very smooth surface, which gives smoother gate edges after etch (less line-edge roughness, better CD control for 0.13 µm gates);
    - poly grain boundaries are columnar and straight; dopants (especially boron) can diffuse quickly along them toward the gate oxide; crystallized a-Si has a different, less columnar grain structure, which reduces boron penetration;
    - the lower deposition temperature saves thermal budget.
  Sources disagree on grain size after crystallization: your slide says "finer grain"; several textbooks report that solid-phase crystallized a-Si yields *larger* but flatter, more equiaxed grains than as-deposited poly. Both agree on the smoother surface and better etch control [Plummer; Wolf Vol. 1; Campbell].
- **How (typical):** LPCVD SiH4, about 520 to 560 °C, 0.2 to 0.5 Torr, about 100 to 200 nm (or Si2H6 at lower temperatures) [Xiao; Plummer].
- **Watch out:** Partial crystallization if the temperature drifts above about 580 °C, low deposition rate, hydrogen content.
- **Today (2020s):** a-Si is now only a dummy gate; it is removed and replaced by high-k and metal gate after the S/D steps. See [D17](flow-D-gaa-backside.md#d17-amorphous-si-deposition-and-cmp), [D51](flow-D-gaa-backside.md#d51-dummy-a-si-removal).
- **Q&A:**
    1. *At what temperature does LPCVD silicon change from amorphous to polycrystalline?* Around 570 to 600 °C (for SiH4 at typical pressures).
    2. *Why does a rough poly surface degrade the gate CD?* The resist and the etch transfer the grain topography into the line edge, so the gate length varies along the width (line-edge roughness), which spreads VT and drive current.

### C50_51 (slides 50/51): PR coating and baking
![cross-section](../figures/C/C50_51.svg)
- **Mask:** none.
- **What happens:** BARC and thin DUV resist on the a-Si.
- **Why:** For the gate mask, the most critical layer of the flow.
- **How (typical):** Thin resist (about 0.25 to 0.4 µm) for best resolution and depth of focus; organic or SiON BARC [Xiao; Quirk].
- **Watch out:** Resist thickness uniformity, BARC thickness (reflectivity).
- **Note on the slides:** slides 50, 53 and 54 are titled "LP-CVD amorphous silicon" by mistake; the pictures show the resist steps. There is no step 52.
- **Q&A:**
    1. *Why is the gate resist thinner than the implant resist?* Thin resist gives higher resolution and larger depth of focus and avoids pattern collapse of narrow lines (aspect ratio below about 3).
    2. *What is the purpose of the bake after coating?* The soft bake removes solvent and densifies the resist so the image is stable and adhesion is good.

### C53: Mask 4: gate & local interconnect
![cross-section](../figures/C/C53.svg)
- **Mask:** Mask 4, gate and local interconnect (poly). Clear field: chrome lines for gates and the poly line on STI.
- **What happens:** Reticle loaded and aligned to Mask 0 marks.
- **Why:** Defines gate length L, the most important dimension in the chip.
- **How (typical):** Overlay to active within tens of nm; strong OPC, sometimes phase-shift reticles [Xiao; Quirk].
- **Watch out:** Gate end-cap over STI, overlay to active.
- **Today (2020s):** Gate pitch is about 45 to 50 nm, gate length 12 to 16 nm, printed by EUV or SADP; a separate gate-cut mask splits the lines. See [D19](flow-D-gaa-backside.md#d19-mask-2-dummy-gate-resist-coat-and-euv-exposure).
- **Q&A:**
    1. *What is a phase-shift mask?* A reticle that shifts the phase of light by 180° in some regions, so that light from neighbouring openings interferes destructively in between, improving contrast for small features.
    2. *Why are phase-shift masks or strong OPC often used on the gate layer?* Gate lines are below the exposure wavelength; contrast and CD control need resolution-enhancement techniques.

### C54: Alignment and exposure
![cross-section](../figures/C/C54.svg)
- **Mask:** Mask 4.
- **What happens:** Resist exposed outside the gate lines.
- **Why:** Latent gate image.
- **How (typical):** KrF scanner with high NA (0.7 to 0.8) and off-axis illumination; ArF at 90 nm [Xiao; Quirk].
- **Watch out:** Focus and dose control (gate CD uniformity is a few nm).
- **Q&A:**
    1. *Resolution with λ = 248 nm, NA = 0.75, k1 = 0.4?* R = 0.4 × 248 / 0.75 ≈ 132 nm: enough for printing 0.13 µm gates (often printed larger, then trimmed in etch).
    2. *What dose control is needed for a 130 nm gate CD within ±10 %?* Dose and focus must be held so the CD stays within about ±13 nm; exposure latitude of a few per cent is typical.

### C55: PEB, development, inspection
![cross-section](../figures/C/C55.svg)
- **Mask:** none (pattern from Mask 4).
- **What happens:** Resist lines remain over the gates and the poly line.
- **Why:** Etch mask for a-Si.
- **How (typical):** PEB, TMAH, CD-SEM on gate lines [Xiao].
- **Watch out:** Pattern collapse, CD drift with PEB temperature.
- **Q&A:**
    1. *What is resist trimming?* A short isotropic O2-based plasma etch shrinks the resist lines before the gate etch, producing gates shorter than lithography alone can print.
    2. *Why is the gate CD measured on special test structures?* CD-SEM needs isolated and dense reference lines at known locations; measuring them tracks lithography drift before etch.

### C56: Etch amorphous silicon
![cross-section](../figures/C/C56.svg)
- **Mask:** none (resist from Mask 4).
- **What happens:** Anisotropic etch of a-Si, stopping on the ultra-thin gate oxide.
- **Why:** Defines the gates and poly local interconnect.
- **How (typical):** HBr/Cl2/O2 in high-density plasma; main etch, endpoint, soft-landing over-etch with selectivity Si:SiO2 above about 100 to 200 [Xiao; Plummer].
- **Watch out:** Gate-oxide breakthrough (only about 2 nm), footing or notching at the gate base, CD bias, plasma charging.
- **Q&A:**
    1. *Gate oxide 2 nm, a-Si 150 nm, over-etch 30 % with selectivity 150. Oxide loss?* Over-etch equals 45 nm of Si; oxide loss = 45/150 = 0.3 nm, acceptable.
    2. *Why is HBr used in gate etch chemistries?* Br forms a silicon bromide sidewall passivation for straight profiles and gives high selectivity to SiO2.

### C57: Strip PR
![cross-section](../figures/C/C57.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** Clean gate stack.
- **How (typical):** O2 ash; wet clean that does not attack the thin gate oxide at the gate foot [Xiao].
- **Watch out:** HF-containing cleans undercut the gate oxide at the gate edge.
- **Q&A:**
    1. *Why avoid HF after the gate etch?* It would etch the exposed thin gate oxide at the gate edge, undercutting the gate.
    2. *Why is the strip after gate etch gentle?* The thin gate oxide is exposed next to the gates; aggressive plasmas or HF would damage or undercut it.

### C58: Wafer clean
![cross-section](../figures/C/C58.svg)
- **Mask:** none.
- **What happens:** Post-etch clean. No drawing change.
- **Why:** Removes etch residues (sidewall polymer) before the high-temperature anneal.
- **How (typical):** SC-1 / dilute chemistries [Xiao].
- **Watch out:** As C57.
- **Q&A:**
    1. *What is the sidewall passivation polymer of a gate etch?* A thin layer of SiOxBry/carbon compounds that protects the gate sidewall from lateral etching; it must be removed after etch.
    2. *What is removed in this clean?* Etch polymer and residues from the gate sidewalls and metal contamination, before the high-temperature anneal and re-oxidation.

### C59: Polysilicon annealing (α-Si → poly) and oxidation
![cross-section](../figures/C/C59.svg)
- **Mask:** none.
- **What happens:** Annealing crystallizes the amorphous gate into polysilicon, and a thin oxide grows on the gate top and sidewalls (poly re-oxidation).
- **Why:** The gate must be polycrystalline for low resistance after doping. Re-oxidation repairs the etch damage at the gate edge, rounds the bottom corners of the gate (lower field, better gate-oxide reliability at the edge), and forms a thin screen for the LDD implants.
- **How (typical):** About 600 to 700 °C to crystallize (or directly during a short oxidation at about 800 to 900 °C), re-oxide about 2 to 5 nm [Xiao; Plummer; Wolf].
- **Watch out:** Bird's-beak-like oxide growth under the gate edge (thickens the gate oxide at the edge, raises VT for short gates); dopant redistribution.
- **Today (2020s):** No polysilicon gate any more: the gate electrode is TiN / TiAlC work-function metal with a W fill. See [D55](flow-D-gaa-backside.md#d55-p-work-function-metal-tin-ald), [D59](flow-D-gaa-backside.md#d59-n-work-function-metal-tialc-tin-ald), [D60](flow-D-gaa-backside.md#d60-gate-fill-metal-w-and-cmp).
- **Q&A:**
    1. *Why round the gate bottom corner?* A sharp corner concentrates the electric field over the gate-drain overlap; rounding reduces gate-induced drain leakage and early oxide breakdown at the edge.
    2. *Why is re-oxidation thickness limited to a few nm?* Oxidant diffuses under the gate edge and thickens the gate oxide there, which degrades short-channel behaviour.

---

## Part 6: LDD, spacers, source/drain (C60 to C86)

### C60: PR coating and baking
![cross-section](../figures/C/C60.svg)
- **Mask:** none.
- **What happens:** Resist coated over the gates for the NMOS LDD loop.
- **Why:** Implant mask (covers PMOS).
- **How (typical):** DUV or i-line resist about 0.4 to 0.8 µm [Xiao].
- **Watch out:** Resist must cover the gate steps fully on the PMOS side.
- **Q&A:**
    1. *How thick must the resist be for an Sb implant at 15 keV?* The range is only about 10 to 15 nm in Si (a few tens of nm in resist); any normal resist blocks it. Thickness here is set by coverage, not stopping.
    2. *Why are LDD implant resists usually thinner than well implant resists?* The LDD ions have very low energy and short range; a thin resist stops them and covers the gate steps.

### C61: Mask 5: NMOS LDD
![cross-section](../figures/C/C61.svg)
- **Mask:** Mask 5, NMOS LDD. Dark field: clear over the NMOS region.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects NMOS for the extension (and usually the halo) implants.
- **How (typical):** Non-critical overlay [Xiao].
- **Watch out:** Edge on STI.
- **Q&A:**
    1. *Which second implant usually uses this same resist at 0.13 µm?* The halo (pocket) implant: p-type (B or In) at a large tilt angle under the gate edges to suppress short-channel effects.
    2. *Which other implant usually shares this mask at 0.13 µm?* The NMOS halo (pocket) implant with p-type ions at a large tilt angle.

### C62: Alignment and exposure
![cross-section](../figures/C/C62.svg)
- **Mask:** Mask 5.
- **What happens:** Resist over the NMOS region exposed.
- **Why:** Latent image of the NMOS window.
- **How (typical):** Non-critical scanner/stepper exposure [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *Why do LDD masks need no OPC?* The window edges fall on STI; their exact shape does not affect the devices.
    2. *Why are LDD windows insensitive to overlay?* The edges fall on STI and the gate defines the implant edge in the channel direction.

### C63: PEB, development, inspection
![cross-section](../figures/C/C63.svg)
- **Mask:** none (pattern from Mask 5).
- **What happens:** NMOS region uncovered.
- **Why:** Implant mask ready.
- **How (typical):** PEB, TMAH [Xiao].
- **Watch out:** Developer must not attack the thin re-oxide (it does not; TMAH does not etch oxide).
- **Q&A:**
    1. *Does TMAH developer etch the thin oxide on the gates?* No; TMAH etches silicon slowly and aluminium, but SiO2 practically not.
    2. *What would happen if resist remained on part of the NMOS island?* That part would get no extension; series resistance rises and the transistor becomes asymmetric.

### C64: NMOS LDD implantation (Sb+)
![cross-section](../figures/C/C64.svg)
- **Mask:** none (resist from Mask 5; gate self-aligns).
- **What happens:** Antimony ions form very shallow n- extensions next to the NMOS gate.
- **Why:** Shallow extensions reduce short-channel effects (junction depth under the gate) and the peak drain field. At this node the "LDD" is really a moderately doped, very shallow source/drain extension.
- **How (typical):** Sb+ about 10¹⁴ to 10¹⁵ cm⁻² at about 5 to 20 keV (or As+ at 1 to 5 keV) [Xiao; Plummer; Wolf Vol. 3].
- **Watch out:** Series resistance if too light; junction depth if anneal too long.
- **Today (2020s):** There is no LDD implant: inner spacers set the gate-to-S/D offset and the S/D is in-situ doped epi. See [D27](flow-D-gaa-backside.md#d27-lateral-sige-indent-for-inner-spacers), [D29](flow-D-gaa-backside.md#d29-inner-spacer-etch-back), [D39](flow-D-gaa-backside.md#d39-nmos-sd-epitaxy-sip).
- **Q&A:**
    1. *Why antimony instead of arsenic or phosphorus for a very shallow n-type extension?* Sb is the heaviest common donor (122 amu): short range at a given energy and the lowest diffusivity, so it stays shallow; it also amorphizes the surface, reducing channeling.
    2. *Why do shallow extensions improve short-channel behaviour?* The drain field penetrates less under the gate when the junction is shallow, so the drain has less influence on the channel barrier (less DIBL, less VT roll-off).

### C65: Strip PR
![cross-section](../figures/C/C65.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** Prepare the PMOS LDD loop.
- **How (typical):** O2 ash + gentle wet clean; aggressive cleans would etch the thin oxide and consume the shallow implanted silicon [Xiao].
- **Watch out:** Silicon and dopant loss in cleans after very shallow implants (dose loss).
- **Q&A:**
    1. *Why is dose loss in cleans important for ultra-shallow junctions?* A large fraction of the dose sits within the top few nm; each nanometre of silicon removed by a clean removes a measurable part of the dose.
    2. *Why must cleans after the extension implant remove as little silicon as possible?* The extension dopants sit in the top few nm; each nm of silicon removed loses dose and raises resistance.

### C66: PR coating and baking
![cross-section](../figures/C/C66.svg)
- **Mask:** none.
- **What happens:** Resist for the PMOS LDD loop.
- **Why:** Implant mask (covers NMOS).
- **How (typical):** As C60 [Xiao].
- **Watch out:** As C60.
- **Q&A:**
    1. *How many lithography loops are needed for LDD in twin-device CMOS?* Two (one per device type), each with coat, mask, exposure, development, implant, strip.
    2. *Why is a new resist coat needed for the PMOS LDD?* The NMOS LDD resist was stripped; the opposite region must now be covered, which needs a new coat and a different mask.

### C67: Mask 6: PMOS LDD
![cross-section](../figures/C/C67.svg)
- **Mask:** Mask 6, PMOS LDD. Dark field: clear over the PMOS region.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects PMOS for extension (and n-type halo) implants.
- **How (typical):** As C61 [Xiao].
- **Watch out:** As C61.
- **Q&A:**
    1. *Which halo species suits the PMOS?* n-type: As or P (or Sb), implanted at a tilt under the PMOS gate edges.
    2. *Why are halos used in short-channel transistors?* They raise the body doping just under the gate edges, reducing drain field penetration (less VT roll-off and DIBL).

### C68: Alignment and exposure
![cross-section](../figures/C/C68.svg)
- **Mask:** Mask 6.
- **What happens:** Resist over the PMOS region exposed.
- **Why:** Latent image of the PMOS window.
- **How (typical):** As C62 [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *Masks 5 and 6 are complements. Could one reticle serve both with opposite resist tone?* In principle with a negative resist for one loop, but mixing tones in one process adds complexity; fabs use two reticles.
    2. *What is the main risk if Masks 5 and 6 overlap at the well boundary?* None for devices here (boundary on STI); in layouts with butted junctions an overlap would counter-dope a region.

### C69: PEB, development, inspection
![cross-section](../figures/C/C69.svg)
- **Mask:** none (pattern from Mask 6).
- **What happens:** PMOS region uncovered.
- **Why:** Implant mask ready.
- **How (typical):** As C63 [Xiao].
- **Watch out:** As C63.
- **Q&A:**
    1. *After development, what protects the NMOS extensions just implanted?* The resist covering the NMOS region.
    2. *Why is development inspection kept short on implant layers?* Only full clearing and gross overlay matter; detailed CD metrology is not needed.

### C70: PMOS LDD implantation (BF2+)
![cross-section](../figures/C/C70.svg)
- **Mask:** none (resist from Mask 6; gate self-aligns).
- **What happens:** BF2+ ions form very shallow p- extensions next to the PMOS gate.
- **Why:** Shallow PMOS extensions; boron is the only practical p-type dopant and diffuses fast, so shallow placement is essential.
- **How (typical):** BF2+ about 10¹⁴ to 10¹⁵ cm⁻² at about 3 to 10 keV (or B+ below 1 keV) [Xiao; Plummer].
- **Watch out:** Boron transient enhanced diffusion; fluorine enhances boron diffusion through thin gate oxide, but the extension implant itself stays in the top few nm of the gate poly, far from the oxide.
- **Q&A:**
    1. *Energy of B in a 5 keV BF2+ implant?* 5 × 11/49 ≈ 1.1 keV.
    2. *Why not use B+ at 1 keV directly?* Beam current at very low energy is small (space-charge blow-up), so throughput is poor; BF2+ at five times the energy delivers the same boron depth with a usable beam.

### C71: Strip PR
![cross-section](../figures/C/C71.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** Prepare spacer deposition.
- **How (typical):** As C65 [Xiao].
- **Watch out:** As C65.
- **Q&A:**
    1. *Why are extension implants done before the spacer and S/D implants after it?* The extension must reach under the gate edge; the deep S/D must be offset away from the channel. The spacer provides that offset.
    2. *Which device region is now fully implanted with extensions?* Both NMOS (Sb) and PMOS (BF2) islands, next to the gates; the deep S/D follow after the spacers.

### C72: CVD USG, CVD nitride
![cross-section](../figures/C/C72.svg)
- **Mask:** none.
- **What happens:** A thin conformal oxide liner and a thicker conformal nitride cover the gates.
- **Why:** Material for the spacers: the oxide liner protects the silicon and gate sidewall and is an etch stop for the nitride etch; nitride gives a spacer whose width is not attacked by later HF cleans (an oxide spacer would shrink).
- **How (typical):** LPCVD/PECVD TEOS oxide about 10 to 20 nm; LPCVD nitride (or low-temperature BTBAS/ALD nitride to save thermal budget) about 40 to 80 nm [Xiao; Wolf].
- **Watch out:** Thermal budget of the LPCVD nitride (700 to 780 °C) diffuses the shallow extensions; conformality on dense gates.
- **Q&A:**
    1. *Why combine a thin oxide with nitride instead of a single film?* The nitride etch stops on the oxide liner, so the silicon is not damaged; nitride resists HF cleans; oxide relieves nitride stress on the gate and silicon.
    2. *Why is low thermal budget nitride (ALD or BTBAS) preferred here at later nodes?* LPCVD at about 750 °C diffuses the ultra-shallow extensions; lower-temperature nitride keeps them shallow.

### C73: Nitride and USG etchback, sidewall spacers
![cross-section](../figures/C/C73.svg)
- **Mask:** none.
- **What happens:** A blanket anisotropic etch removes nitride and oxide from flat surfaces, leaving L-shaped oxide liners and nitride spacers on the gate sidewalls; the S/D silicon is exposed.
- **Why:** The spacers set the offset for the deep S/D implants and separate gate and S/D silicide.
- **How (typical):** CHF3/CF4/O2/Ar plasma, endpoint on oxide then short oxide clear-out; spacer width about 40 to 80 nm [Xiao; Plummer].
- **Watch out:** Spacer width variation, silicon recess at S/D (thin SOI is sensitive), STI recess.
- **Today (2020s):** Spacers are low-k (SiOCN, k about 4 to 5) made by ALD, plus SiN inner spacers between the sheets. See [D24](flow-D-gaa-backside.md#d24-spacer-and-bdi-deposition-low-k-ald), [D28](flow-D-gaa-backside.md#d28-inner-spacer-deposition-sin-ald).
- **Q&A:**
    1. *Why is silicon recess during the spacer etch more dangerous in SOI?* The S/D silicon film is thin; recess reduces the volume available for silicide and raises series resistance, and could even reach the BOX.
    2. *What sets the spacer width?* Mainly the deposited nitride + oxide thickness and the over-etch; width controls the distance between deep S/D and channel.

### C74: PR coating and baking
![cross-section](../figures/C/C74.svg)
- **Mask:** none.
- **What happens:** Resist for the NMOS S/D loop.
- **Why:** Implant mask (covers PMOS).
- **How (typical):** As C60; thick enough to stop the heavier, higher-energy As S/D implant with margin [Xiao].
- **Watch out:** As C60.
- **Q&A:**
    1. *Is resist hardening worse in this loop than in the LDD loop?* Yes; the dose is about 10 × higher (10¹⁵ to 10¹⁶ cm⁻²).
    2. *Why does the S/D implant resist need a cure or hard bake?* The high dose heats the resist; without a cure it can flow or outgas, distorting the mask.

### C75: Mask 7: NMOS S/D
![cross-section](../figures/C/C75.svg)
- **Mask:** Mask 7, NMOS S/D (N+ select). Dark field: clear over NMOS.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects NMOS for the deep n+ implant (and n+ gate doping, plus N-well contacts in a full layout).
- **How (typical):** Non-critical [Xiao].
- **Watch out:** At abutting n+/p+ regions (butted contacts, gate lines crossing from NMOS to PMOS) the select edge matters.
- **Q&A:**
    1. *Why must the NMOS gate receive the n+ implant?* The gate poly is undoped; this implant makes it n+ (low resistance, correct work function for NMOS).
    2. *Why must the NMOS gate be open during the S/D implant?* The implant dopes the poly gate n+, which is required for the NMOS work function and low gate resistance.

### C76: Alignment and exposure
![cross-section](../figures/C/C76.svg)
- **Mask:** Mask 7.
- **What happens:** NMOS region exposed.
- **Why:** Latent image.
- **How (typical):** As C62 [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *Why is the same open region used for the LDD and the S/D in the drawing, yet two masks exist?* In real layouts the S/D select also opens N-well taps and some n+ resistors that do not receive LDD; the two layers differ in places outside this cross-section.
    2. *Why is the N+ select edge important at gate lines that cross from NMOS to PMOS?* The gate line changes from n+ to p+ at the select boundary; a misplaced edge leaves undoped or counter-doped poly that raises resistance.

### C77: PEB, development, inspection
![cross-section](../figures/C/C77.svg)
- **Mask:** none (pattern from Mask 7).
- **What happens:** NMOS region uncovered.
- **Why:** Implant mask ready.
- **How (typical):** As C63; hard bake or UV cure for the heavy implant [Xiao].
- **Watch out:** As C63.
- **Q&A:**
    1. *What does a deep-UV cure do to resist before high-dose implants?* It cross-links the resist surface so it does not flow or outgas under ion-beam heating.
    2. *Why is a hard bake or UV cure applied after this development?* To harden the resist against heating and outgassing during the high-dose arsenic implant.

### C78: NMOS S/D implantation (As+)
![cross-section](../figures/C/C78.svg)
- **Mask:** none (resist from Mask 7; gate and spacer self-align).
- **What happens:** High-dose arsenic forms deep n+ source/drain outside the spacers; in thin SOI the n+ reaches down to the BOX. The gate is doped n+.
- **Why:** Low-resistance S/D and n+ gate.
- **How (typical):** As+ about 2×10¹⁵ to 5×10¹⁵ cm⁻², about 10 to 40 keV [Xiao; Plummer].
- **Watch out:** Full amorphization of the thin SOI film: if no crystalline seed remains above the BOX, the film cannot regrow epitaxially and becomes polycrystalline (high resistance). The energy is chosen to keep a crystalline layer at the bottom.
- **Today (2020s):** S/D implants were replaced by in-situ doped epitaxy (Si:P for NMOS, SiGe:B for PMOS) grown from the sheet ends. See [D39](flow-D-gaa-backside.md#d39-nmos-sd-epitaxy-sip), [D45](flow-D-gaa-backside.md#d45-pmos-sd-epitaxy-sigeb).
- **Q&A:**
    1. *Why must an SOI S/D implant not amorphize the whole film?* Recrystallization (solid-phase epitaxy) needs a crystalline seed beneath; on the amorphous BOX no seed exists, so a fully amorphized film regrows polycrystalline.
    2. *Why is As preferred over P for the deep NMOS S/D at this node?* Arsenic diffuses less and gives steeper, shallower junctions; phosphorus would diffuse too far during anneals.

### C79: Strip PR
![cross-section](../figures/C/C79.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** Prepare PMOS S/D loop.
- **How (typical):** Ash with careful ramp (heavy implant crust), then wet clean [Xiao].
- **Watch out:** Popping, residues.
- **Q&A:**
    1. *Why might a fab use a dedicated "high-dose implant strip" recipe?* The carbonized crust needs a different chemistry (for example with forming gas or fluorine additions) and slow heating to avoid popping and residue.
    2. *What is resist popping and how is it avoided here?* Solvent trapped under the implant-hardened crust boils during fast ashing and blows residue around; slow temperature ramps or special strip recipes prevent it.

### C80: PR coating and baking
![cross-section](../figures/C/C80.svg)
- **Mask:** none.
- **What happens:** Resist for the PMOS S/D loop.
- **Why:** Implant mask (covers NMOS).
- **How (typical):** As C74 [Xiao].
- **Watch out:** As C74.
- **Q&A:**
    1. *Which device is protected in this loop?* NMOS (resist over it), so boron does not counter-dope its n+ regions.
    2. *Which implant can follow in this loop besides the PMOS S/D?* Often a PMOS gate pre-doping or a pre-amorphization implant; in this flow only the boron S/D implant is shown.

### C81: Mask 8: PMOS S/D
![cross-section](../figures/C/C81.svg)
- **Mask:** Mask 8, PMOS S/D (P+ select). Dark field: clear over PMOS.
- **What happens:** Reticle loaded and aligned. No layer change.
- **Why:** Selects PMOS for deep p+ S/D and p+ gate doping.
- **How (typical):** As C75 [Xiao].
- **Watch out:** As C75.
- **Q&A:**
    1. *What gate doping results for PMOS, and why is it preferred at this node?* p+ poly, giving a surface-channel PMOS with good short-channel control (see Flow B, B14).
    2. *Which of Mask 8's edges affects transistor dimensions?* None directly; the spacers and gate set the S/D edges, the mask only selects the PMOS islands.

### C82: Alignment and exposure
![cross-section](../figures/C/C82.svg)
- **Mask:** Mask 8.
- **What happens:** PMOS region exposed.
- **Why:** Latent image.
- **How (typical):** As C76 [Xiao].
- **Watch out:** None specific.
- **Q&A:**
    1. *What would happen if Mask 8 were misaligned so that its window overlapped an NMOS drain?* Boron would counter-dope part of the n+ drain: higher resistance or a p-n junction inside the drain.
    2. *Why is the PMOS S/D implant done after the NMOS S/D?* Boron diffuses faster; doing it later reduces the thermal steps it sees before the activation anneal.

### C83: PEB, development, inspection
![cross-section](../figures/C/C83.svg)
- **Mask:** none (pattern from Mask 8).
- **What happens:** PMOS region uncovered.
- **Why:** Implant mask ready.
- **How (typical):** As C77 [Xiao].
- **Watch out:** As C77.
- **Q&A:**
    1. *Why inspect overlay even on non-critical implant layers?* Gross misalignment (for example a wrong reticle or rotated wafer) would destroy the wafer; a quick check catches it before the implant.
    2. *What would a resist residue do on a PMOS drain?* Block part of the boron dose, giving a high-resistance drain or poor silicide formation later.

### C84: PMOS S/D implantation (B+)
![cross-section](../figures/C/C84.svg)
- **Mask:** none (resist from Mask 8; gate and spacer self-align).
- **What happens:** Boron forms deep p+ S/D outside the spacers; the PMOS gate becomes p+.
- **Why:** Low-resistance PMOS S/D and p+ gate.
- **How (typical):** B+ about 1 to 5 keV or BF2+ 5 to 20 keV, 2×10¹⁵ to 5×10¹⁵ cm⁻² [Xiao; Plummer].
- **Watch out:** Boron penetration from p+ gate through the 2 nm oxide during anneal (nitrided oxide needed); channeling of light B ions.
- **Today (2020s):** As for C78: SiGe:B epitaxy, which also strains the PMOS channel. See [D45](flow-D-gaa-backside.md#d45-pmos-sd-epitaxy-sigeb).
- **Q&A:**
    1. *Why is boron penetration a gate-oxide problem only for PMOS?* Only the PMOS gate is p+ (boron-doped); arsenic and phosphorus in the NMOS gate diffuse far less through SiO2.
    2. *Why is BF2 sometimes preferred over B for the PMOS S/D?* It gives shallower boron profiles at usable beam energies and amorphizes the surface, reducing channeling.

### C85: Strip PR
![cross-section](../figures/C/C85.svg)
- **Mask:** none.
- **What happens:** Resist removed; all implants are done.
- **Why:** Prepare activation anneal.
- **How (typical):** As C79 [Xiao].
- **Watch out:** As C79.
- **Q&A:**
    1. *How many implant steps has the transistor module received so far?* Well (2), VT (2), LDD (2), S/D (2): eight, plus halos in a real 0.13 µm flow.
    2. *Why are all implants finished before the activation anneal?* One spike anneal activates every implant at once with the smallest total thermal budget.

### C86: Rapid thermal annealing (activation)
![cross-section](../figures/C/C86.svg)
- **Mask:** none.
- **What happens:** A very short high-temperature anneal activates all dopants, recrystallizes amorphous regions, and diffuses the junctions slightly.
- **Why:** Maximum activation with minimum diffusion: shallow, low-resistance junctions.
- **How (typical):** Spike anneal: ramp at about 100 to 250 °C/s to about 1000 to 1075 °C with no hold time, then fast cool; lamp-based single-wafer RTP [Xiao; Plummer]. Flash and laser anneals followed at later nodes (see today.md).
- **Watch out:** Temperature non-uniformity across the wafer (pattern effects: emissivity differences), slip, transient enhanced diffusion, dopant deactivation in later thermal steps.
- **Today (2020s):** Activation uses spike plus millisecond (laser or flash) anneal, limited by Ge interdiffusion in the sheet stack. See [D47](flow-D-gaa-backside.md#d47-dopant-activation-anneal-spike-and-millisecond).
- **Q&A:**
    1. *Why a "spike" anneal instead of a fixed soak time?* Activation is fast at peak temperature while diffusion length grows with √(Dt); minimizing the time at temperature keeps junctions shallow.
    2. *What are pattern effects in RTP?* Regions with different film stacks absorb and emit lamp radiation differently, so local temperatures differ by several degrees, changing activation and diffusion.

---

## Part 7: Cobalt salicide (C87 to C90)

### C87: Argon sputtering etch (native oxide removal)
![cross-section](../figures/C/C87.svg)
- **Mask:** none.
- **What happens:** Ar+ ions sputter away the native oxide on S/D and gate tops, in the vacuum cluster tool directly before Co deposition.
- **Why:** Co must react with silicon; even 1 nm of oxide prevents uniform silicide formation (Co is less able than Ti to reduce SiO2).
- **How (typical):** RF sputter etch, removing about 2 to 5 nm SiO2-equivalent; no air break before Co deposition [Xiao].
- **Watch out:** Sputter damage of the shallow junctions, charging, removal of too much spacer or STI oxide.
- **Q&A:**
    1. *Why is native-oxide removal more critical for Co than for Ti salicide?* Ti reduces thin SiO2 (high oxygen affinity), so it can react through a thin native oxide; Co cannot, so the interface must be clean.
    2. *Why is the sputter etch done in the same vacuum system as the Co deposition?* Any air exposure after the clean would regrow native oxide in seconds to minutes, defeating the clean.

### C88: Co and TiN sputtering deposition
![cross-section](../figures/C/C88.svg)
- **Mask:** none.
- **What happens:** A thin Co film and a thin TiN cap are sputtered over the whole wafer.
- **Why:** Co is the silicide metal. The TiN cap:
    - protects Co from oxygen and moisture in the RTP chamber (Co oxidizes easily, and oxygen disturbs silicide formation);
    - improves silicide morphology and uniformity (smoother CoSi2, less agglomeration);
    - is removed afterwards together with unreacted Co.
- **How (typical):** Co about 8 to 15 nm, TiN about 10 to 20 nm, PVD in one cluster tool [Xiao; Plummer]. Some flows use a Ti cap or Ti interlayer instead.
- **Watch out:** Oxygen contamination between Co and TiN depositions, thickness control (sets silicide thickness and junction consumption).
- **Q&A:**
    1. *Name two reasons for the TiN cap on Co.* Prevents oxidation of Co during anneal; gives a smoother, more uniform CoSi2.
    2. *How thick is the CoSi2 formed from 10 nm Co, and how much Si does it consume?* About 35 nm CoSi2, consuming about 36 nm Si.

### C89: Rapid thermal annealing (CoSi2 formation)
![cross-section](../figures/C/C89.svg)
- **Mask:** none.
- **What happens:** Co reacts with silicon where they touch (S/D, gate tops) to form cobalt silicide; on oxide and nitride (spacers, STI) Co stays unreacted.
- **Why:** Low-resistance S/D and gate; CoSi2 has no narrow-line effect, unlike TiSi2 (Flow B), so it works on 0.13 µm gates.
- **How (typical):** Usually two anneals: RTP 1 at about 450 to 550 °C (Co2Si/CoSi, high resistivity), selective strip (C90), RTP 2 at about 700 to 850 °C (CoSi2, about 15 to 20 µΩ·cm). The slide shows one anneal before the strip. About 3.6 nm Si is consumed per nm Co, and CoSi2 is about 3.5 × the Co thickness [Xiao; Plummer; Campbell].
- **Watch out:** Silicon consumption in thin SOI films (the silicide must not reach the BOX, or the contact resistance to the channel rises); junction leakage; bridging if RTP 1 is too hot.
- **Today (2020s):** Salicide on the whole S/D is gone; a thin TiSi forms only at the bottom of the contact trench. See [D67](flow-D-gaa-backside.md#d67-titin-liner-and-tisi-silicide-anneal).
- **Q&A:**
    1. *10 nm Co reacts to CoSi2. Si consumed and silicide thickness?* Si ≈ 3.6 × 10 = 36 nm; CoSi2 ≈ 35 nm. In a 50 nm SOI film, only about 14 nm of silicon would remain under the silicide.
    2. *Why does CoSi2 not show the narrow-line effect of TiSi2?* CoSi2 forms through intermediate phases by diffusion without a nucleation-limited phase transformation like C49 to C54; its resistance does not rise on narrow lines (down to about 40 nm, where NiSi took over).
    3. *Compare Ti, Co, and Ni salicides in Si consumption per nm metal.* About 2.27 (TiSi2), 3.64 (CoSi2), 1.83 (NiSi) nm Si per nm metal; NiSi consumes the least, which helped at the 65 nm node.

### C90: Strip TiN and unreacted Co
![cross-section](../figures/C/C90.svg)
- **Mask:** none.
- **What happens:** A selective wet etch removes the TiN cap and the unreacted Co from spacers and STI, leaving silicide only on S/D and gates.
- **Why:** Self-alignment: without this strip, metal on the spacers would short gate to source/drain.
- **How (typical):** SPM (H2SO4 : H2O2) or HCl/H2O2-based mixtures for Co, SC-1 for TiN; then (usually) RTP 2 to convert to CoSi2 [Xiao; Plummer].
- **Watch out:** Incomplete removal (bridging, leakage), attack of the silicide.
- **Q&A:**
    1. *Why is the strip selective?* The chemistry dissolves metallic Co and TiN much faster than CoSi2, oxide, or nitride.
    2. *What would happen if the RTP 2 anneal were skipped?* The silicide would remain in the CoSi phase with higher resistivity; RTP 2 converts it to low-resistivity CoSi2.

---

## Part 8: Contacts and W local interconnect (C91 to C112)

### C91: PECVD nitride (contact etch stop)
![cross-section](../figures/C/C91.svg)
- **Mask:** none.
- **What happens:** A thin nitride covers transistors and STI (contact etch-stop layer, CESL).
- **Why:** The contact and local-interconnect etch stops on it, so contacts can overlap STI and spacers (borderless contacts) and the long PSG etch does not damage the silicide; it also blocks P from the PSG and mobile ions.
- **How (typical):** PECVD nitride at about 400 to 480 °C (low thermal budget to protect CoSi2 and junctions), about 30 to 80 nm. From the 90 nm node, the CESL stress was engineered (tensile over NMOS, compressive over PMOS) to boost mobility (see today.md) [Xiao; Plummer].
- **Watch out:** Hydrogen in the film (affects reliability), conformality between closely spaced gates.
- **Today (2020s):** The CESL is still used, only 3 to 5 nm thick; it is the etch stop for the self-aligned contact. See [D48](flow-D-gaa-backside.md#d48-contact-etch-stop-layer-sin-cesl).
- **Q&A:**
    1. *Why PECVD here instead of LPCVD nitride?* LPCVD needs 700 to 800 °C, which would degrade CoSi2 and diffuse shallow junctions.
    2. *How can this nitride improve transistor speed at the 90 nm node?* A tensile nitride over NMOS and a compressive one over PMOS strain the channel and raise electron and hole mobility respectively.

### C92: HDP-CVD PSG
![cross-section](../figures/C/C92.svg)
- **Mask:** none.
- **What happens:** Phosphosilicate glass fills between gates and covers everything (pre-metal dielectric, PMD).
- **Why:** PMD isolates the transistors from the metal; P getters mobile ions; HDP fills the narrow gaps between closely spaced gates without voids. No reflow is needed (and the thermal budget would not allow it) because CMP planarizes.
- **How (typical):** HDP-CVD SiH4/O2/PH3/Ar, about 3 to 6 wt% P, 400 to 600 nm (drawn thicker) [Xiao; Wolf].
- **Watch out:** Voids between gates (later filled by W: shorts between contacts, "W stringers"), plasma damage, moisture uptake.
- **Today (2020s):** ILD0 is flowable CVD oxide; it is polished to open the dummy gates. See [D49](flow-D-gaa-backside.md#d49-ild0-deposition-flowable-cvd-and-anneal), [D50](flow-D-gaa-backside.md#d50-cmp-to-open-the-dummy-gates).
- **Q&A:**
    1. *Why is BPSG with reflow no longer used here?* Reflow needs about 800 to 900 °C, which would degrade CoSi2 and the shallow junctions; CMP provides planarity instead.
    2. *Why is the PSG deposited thicker than the final PMD?* CMP removes the excess and the topography from the gates; enough overfill is needed to planarize.

### C93: CMP PSG
![cross-section](../figures/C/C93.svg)
- **Mask:** none.
- **What happens:** Oxide CMP planarizes the PSG to a target thickness above the gates.
- **Why:** Flat surface for the critical contact lithography and for the W damascene local interconnect.
- **How (typical):** Silica slurry oxide CMP, thickness control by in-situ optical monitoring; post-CMP clean [Xiao; Campbell].
- **Watch out:** Over-polish exposing the nitride on the gate tops, thickness variation (sets contact depth and W LI height).
- **Q&A:**
    1. *What sets the target PSG thickness after CMP?* Enough margin above the gate tops (no exposure of gates) while keeping contacts short and the W LI thickness as designed.
    2. *What would over-polishing the PSG expose?* The CESL nitride and silicide on top of the gates; contacts and local interconnect could then short to the gates.

### C94: PR coating and baking
![cross-section](../figures/C/C94.svg)
- **Mask:** none.
- **What happens:** BARC and resist on the planar PSG.
- **Why:** For the contact and local-interconnect mask: very small holes and narrow trenches, a critical layer.
- **How (typical):** Thin DUV resist, BARC [Xiao; Quirk].
- **Watch out:** Resist thickness and BARC for small holes.
- **Q&A:**
    1. *Why are contact holes harder to print than lines of the same width?* A small hole collects light only through a small 2D opening; image contrast and depth of focus are lower than for long lines.
    2. *Why is resist poisoning a risk on this layer?* The CESL nitride below the PSG can release amines that neutralize the photo-acid in chemically amplified resist.

### C95: Mask 9: contact and local interconnect
![cross-section](../figures/C/C95.svg)
- **Mask:** Mask 9, contact and local interconnect. Dark field: small squares (contacts) and slots (local-interconnect straps) are clear.
- **What happens:** Reticle loaded and aligned to Mask 4 (gate) and Mask 1 (active).
- **Why:** One mask defines both point contacts and W "local interconnect" straps that connect nearby nodes directly at the device level (here the NMOS and PMOS drains), saving Metal 1 tracks.
- **How (typical):** Critical overlay to gate (tens of nm) [Xiao].
- **Watch out:** Contact-to-gate shorts if overlay is off (the nitride stop helps only for STI and spacer overlap, not for direct landing on the gate).
- **Today (2020s):** Contacts are self-aligned to SiN gate caps, and gate contacts sit over the active area using two different cap materials. See [D62](flow-D-gaa-backside.md#d62-sin-gate-cap-deposition-and-cmp), [D65](flow-D-gaa-backside.md#d65-self-aligned-contact-etch-oxide-then-cesl), [D69](flow-D-gaa-backside.md#d69-contact-recess-and-sic-cap), [D73](flow-D-gaa-backside.md#d73-vg-etch-through-the-gate-cap-strip-resist).
- **Q&A:**
    1. *What is a W local interconnect, and what does it save?* A W-filled slot in the PMD connecting device terminals (for example drains of the inverter) without going up to Metal 1; it frees Metal 1 routing tracks and shrinks cell area.
    2. *Why combine contacts and local interconnect on one mask?* Both are W-filled openings in the same PMD, so one lithography, one etch, and one fill form both, saving a mask and process steps.

### C96: Alignment and exposure
![cross-section](../figures/C/C96.svg)
- **Mask:** Mask 9.
- **What happens:** Resist exposed at contacts and the LI slot.
- **Why:** Latent image.
- **How (typical):** KrF/ArF scanner, possibly attenuated phase-shift reticle for holes [Xiao; Quirk].
- **Watch out:** Different optimal dose for holes and slots on one mask (OPC biases compensate).
- **Q&A:**
    1. *Why may holes and slots on one reticle need different OPC biases?* At the same dose, isolated small holes print smaller than long slots; the reticle sizes are biased so both print at target.
    2. *Why is focus control easier on this layer than in Flow A?* The PMD has been planarized by CMP, so the whole field is flat.

### C97: PEB, development, inspection
![cross-section](../figures/C/C97.svg)
- **Mask:** none (pattern from Mask 9).
- **What happens:** Openings developed in the resist.
- **Why:** Etch mask for PSG.
- **How (typical):** PEB, TMAH, CD-SEM of holes [Xiao].
- **Watch out:** Missing or partially open holes.
- **Q&A:**
    1. *How are missing holes detected before etch?* Optical/e-beam inspection of the pattern; electrically only later with contact chains.
    2. *Which defect is checked with special care on contact layers?* Missing or unopened holes; a single missing contact makes a circuit fail.

### C98: Etch PSG
![cross-section](../figures/C/C98.svg)
- **Mask:** none (resist from Mask 9).
- **What happens:** Oxide etch through the PSG stops on the nitride CESL; a short nitride etch then opens to the CoSi2 (and onto the STI under the LI slot).
- **Why:** Opens contacts and the LI trench in one step.
- **How (typical):** C4F8/C5F8/CO/O2/Ar high-density or capacitively coupled plasma with high oxide:nitride selectivity (above about 10 to 20); then CHF3/O2 nitride etch [Xiao; Plummer].
- **Watch out:** Etch stop in small holes, different depths (over gates vs S/D vs STI), over-etch into silicide.
- **Q&A:**
    1. *Why must the nitride step be short and selective?* The underlying CoSi2 is thin; over-etch thins it and raises contact resistance; on STI the over-etch recesses the oxide.
    2. *Why is the LI slot etched in the same step as the contacts?* It has the same depth target (to silicide or STI) and stop layer (CESL), so one etch serves both.

### C99: Strip PR
![cross-section](../figures/C/C99.svg)
- **Mask:** none.
- **What happens:** Resist removed; holes and slot open to CoSi2 and STI.
- **Why:** Clean openings for metal.
- **How (typical):** O2 ash + dilute cleans compatible with CoSi2 (no strong oxidizers that attack silicide) [Xiao].
- **Watch out:** Polymer residues in holes, silicide oxidation.
- **Q&A:**
    1. *Why avoid long piranha cleans now?* The CoSi2 at the bottom of the holes is exposed; strong oxidizers can attack or oxidize it.
    2. *Why must the strip not oxidize the CoSi2 at the contact bottoms?* Silicide oxide raises contact resistance and may not be fully removed by the later pre-clean.

### C100: Argon sputtering etch
![cross-section](../figures/C/C100.svg)
- **Mask:** none.
- **What happens:** Ar+ sputter clean in the metal deposition tool removes native oxide and residue from the contact bottoms. No visible layer change.
- **Why:** Low contact resistance between Ti and CoSi2.
- **How (typical):** RF sputter etch, removing a few nm of oxide equivalent, no vacuum break before Ti [Xiao].
- **Watch out:** Resputtering of material onto hole sidewalls, faceting of hole tops, removal of silicide.
- **Note on the slides:** the slide numbering jumps from 100 to 110 after this step.
- **Q&A:**
    1. *Why does a sputter clean facet the top corners of holes?* Sputter yield peaks at about 45° incidence, so corners are eroded faster than flat surfaces.
    2. *What happens to the top corners of the holes during sputtering?* They are faceted (rounded) because sputtering is fastest at about 45°; this slightly widens the hole top.

### C110: Ti and TiN sputtering (glue/barrier)
![cross-section](../figures/C/C110.svg)
- **Mask:** none.
- **What happens:** Thin Ti and TiN line the holes and slot and cover the PSG.
- **Why:** Ti reduces residual oxide and lowers contact resistance; TiN blocks WF6 from attacking Ti and Si and provides a nucleation surface for W (as in Flow B).
- **How (typical):** Ionized PVD Ti about 5 to 20 nm, CVD (MOCVD or TiCl4-based) TiN about 5 to 15 nm for good conformality in high-aspect-ratio holes [Xiao; Wolf].
- **Watch out:** Overhang at the hole top (pinches off the W fill: voids), poor bottom coverage.
- **Q&A:**
    1. *Why did fabs switch from PVD to CVD TiN for small contacts?* PVD coverage on the sidewalls and bottom drops at high aspect ratios; CVD TiN is conformal.
    2. *Why is Ti placed under TiN and not the reverse?* Ti must touch the silicide to reduce residual oxide and form a low-resistance contact; TiN on top shields Ti from WF6.

### C111: Tungsten CVD
![cross-section](../figures/C/C111.svg)
- **Mask:** none.
- **What happens:** Conformal W fills the contacts and the LI slot and covers the wafer.
- **Why:** Fills small contacts and the LI trench completely.
- **How (typical):** Nucleation layer with WF6 + SiH4 or B2H6 (often pulsed nucleation layer), then bulk WF6 + H2 at about 390 to 450 °C; W thickness slightly more than half the widest opening to be filled [Xiao; Plummer].
- **Watch out:** Seams and voids (keyholes), fluorine attack (volcanoes), high stress of thick W films.
- **Today (2020s):** Trench contacts use Co (or W, with Ru coming); small vias use W or barrier-less Ru. See [D68](flow-D-gaa-backside.md#d68-cobalt-contact-fill-and-cmp), [D77](flow-D-gaa-backside.md#d77-via-liner-w-fill-and-cmp-vg-and-vd).
- **Q&A:**
    1. *The LI slot is much wider than the contacts. How does conformal W fill it?* A conformal film fills any trench whose width is less than twice the film thickness; for wider structures W must be thicker or the slot narrower. In real layouts LI slots are narrow (similar to contacts) but long.
    2. *Why does a W film often show a seam along the centre of a contact?* Conformal growth from both sidewalls meets in the middle; the meeting plane is a weak seam that CMP or later steps can open.

### C112: W, TiN, Ti CMP
![cross-section](../figures/C/C112.svg)
- **Mask:** none.
- **What happens:** CMP removes W, TiN, and Ti from the PSG surface, leaving W contacts and the W local-interconnect strap (a W damascene) flush with the PSG.
- **Why:** Isolates the plugs and straps and gives a flat surface for the Cu levels.
- **How (typical):** Alumina or silica slurry with H2O2 or ferric nitrate oxidizer; separate barrier-polish step; post-CMP brush clean [Xiao; Campbell].
- **Watch out:** Recess or dishing of wide W straps, PSG erosion, W residues causing shorts, plug corrosion in the slurry.
- **Q&A:**
    1. *Why is a wide W feature dished more than a small plug?* The polishing pad bends into wide soft regions and keeps removing W after the PSG surface is reached.
    2. *W resistivity is about 10 µΩ·cm in bulk but higher in thin features. Why?* Grain-boundary and surface scattering in narrow, fine-grained films, plus the high-resistivity Ti/TiN liner occupying part of the cross-section.

---

## Part 9: Copper level 1, via-first dual damascene with partial via (C113 to C135)

**Why damascene?** Copper cannot be patterned by plasma etching at practical temperatures (copper chlorides and fluorides are not volatile below about 200 °C), and it diffuses fast into silicon and oxides. Damascene turns the order around: the dielectric is patterned first, then copper fills the trenches and vias and CMP removes the excess. Dual damascene fills via and trench together in one metallization. The four Cu levels in this flow show four ways to pattern via and trench: via first with partial via (level 1), trench first (level 2), embedded via hard mask / self-aligned (level 3), and full via first (levels 4 and 5) [Xiao; Plummer; Campbell].

**The dielectric stack of one level** (bottom to top): SiC seal, SOD low-k (via level), SiC etch stop, SOD low-k (trench level), PE-TEOS cap.

### C113: PECVD SiC seal layer
![cross-section](../figures/C/C113.svg)
- **Mask:** none.
- **What happens:** A thin silicon carbide (SiC, often SiCN or SiCO) film covers the W plugs, W local interconnect, and PSG.
- **Why:** Above copper (later levels) this layer seals the Cu top surface: it is a Cu diffusion barrier, prevents Cu oxidation, and is the etch stop when the via above opens. Here, on the W/PSG level, it mainly serves as the etch stop for the Copper 1 via etch and as a barrier for moisture from the low-k. SiC (k about 4 to 5) replaced silicon nitride (k about 7) as the cap because it lowers the effective capacitance.
- **How (typical):** PECVD from trimethylsilane (3MS) or tetramethylsilane (4MS) with He/NH3, about 350 to 400 °C, 30 to 60 nm [Xiao; Wolf].
- **Watch out:** Adhesion to the underlying surface (delamination during CMP), leakage, thickness (it adds capacitance).
- **Q&A:**
    1. *Why replace the nitride cap by SiC in Cu/low-k interconnect?* Nitride has k ≈ 7, which raises the effective dielectric constant of the whole stack; SiC-based films have k ≈ 4 to 5 and still block Cu diffusion and serve as etch stops.
    2. *Why does copper need a cap on all sides?* Cu diffuses into SiO2 and low-k under electric field and temperature, causing leakage and dielectric breakdown; barrier metal covers the bottom and sides, and the dielectric cap covers the top.

### C114: SOD coating
![cross-section](../figures/C/C114.svg)
- **Mask:** none.
- **What happens:** A liquid low-k precursor is spin-coated; it planarizes well, giving a flat film of the via-level dielectric.
- **Why:** Low dielectric constant lowers line-to-line capacitance, hence RC delay, power, and crosstalk. Spin-on deposition gives low-k materials that are hard to make by CVD and planarizes the surface.
- **How (typical):** Spin-on dielectric (SOD) such as an organic polymer (for example SiLK, k ≈ 2.6 to 2.7), hydrogen or methyl silsesquioxane (HSQ, MSQ, k ≈ 2.7 to 3.0), or porous versions (k ≈ 2.2 to 2.5); thickness about 0.3 to 0.5 µm; spin then hot-plate bakes about 150 to 300 °C to drive off solvent [Xiao; Plummer; Wolf]. Many fabs used CVD carbon-doped oxide (SiCOH, k ≈ 2.7 to 3.0) instead of SOD from the 90 nm node on.
- **Watch out:** Thickness uniformity, poor adhesion, moisture uptake, low mechanical strength (cracking and delamination in CMP and packaging).
- **Today (2020s):** Spin-on low-k was abandoned; PECVD SiCOH (k about 2.7 to 3.0) is the standard. See [D78](flow-D-gaa-backside.md#d78-sicn-etch-stop-and-sicoh-low-k-m0-level).
- **Q&A:**
    1. *Line capacitance changes from k = 4.0 (USG) to k = 2.7. By what factor does RC delay drop (same R)?* 2.7/4.0 = 0.675, about 33 % lower.
    2. *Name one reason why spin-on was attractive and one why CVD SiCOH won.* Spin-on gives very low k and good planarization cheaply; CVD SiCOH has better mechanical strength, adhesion, and integration with existing CVD tools.

### C115: SOD cure
![cross-section](../figures/C/C115.svg)
- **Mask:** none.
- **What happens:** A furnace or hot-plate cure crosslinks the spin-on film and removes residual solvent (no visible change in the drawing).
- **Why:** Uncured films are soft, outgas, and change thickness; curing gives final k, mechanical strength, and chemical resistance.
- **How (typical):** About 400 to 450 °C, 30 to 60 min in N2 (oxygen-free, because oxygen degrades organic and SiCH3 films) [Xiao; Wolf].
- **Watch out:** Shrinkage, stress, cracking above a critical thickness, oxygen contamination raising k.
- **Q&A:**
    1. *Why must the cure ambient be oxygen-free?* Oxygen oxidizes the organic or Si-CH3 groups that give the low k, turning the film into a higher-k, water-absorbing oxide.
    2. *What would happen if the SOD were not fully cured before the next deposition?* It would outgas solvent and water during the SiC deposition, causing poor adhesion, bubbles, and thickness change.

### C116: PECVD SiC etch stop
![cross-section](../figures/C/C116.svg)
- **Mask:** none.
- **What happens:** A thin SiC layer is deposited on the cured via-level SOD.
- **Why:** It is the etch stop for the trench etch: the trench depth is set by this layer, not by etch time. This gives uniform trench depth (line resistance) across the wafer and between dense and isolated lines.
- **How (typical):** PECVD SiC, about 20 to 50 nm [Xiao].
- **Watch out:** Added capacitance (many processes later dropped the middle etch stop and used timed trench etches to lower k-effective).
- **Q&A:**
    1. *Give the trade-off of a middle etch-stop layer.* Better trench-depth control versus higher effective k (SiC has a higher k than the low-k dielectric).
    2. *Why must the etch-stop layer be thin?* SiC has a higher k than the SOD; every nanometre raises the effective dielectric constant between lines.

### C117: SOD coating and curing
![cross-section](../figures/C/C117.svg)
- **Mask:** none.
- **What happens:** The second SOD layer (trench level) is spun on and cured.
- **Why:** The trench-level dielectric that will hold the Copper 1 lines.
- **How (typical):** As C114 and C115; thickness equals the desired Cu line height (about 0.3 to 0.5 µm) [Xiao].
- **Watch out:** As C114/C115; adhesion of SOD on SiC.
- **Q&A:**
    1. *Which layer thickness sets the Cu line thickness in a damascene process?* The trench-level dielectric (between the etch stop and the cap), minus the cap loss in CMP.
    2. *Why is the trench-level SOD spun on top of the SiC instead of depositing one thick SOD?* The SiC etch stop between the two SOD layers is needed to control trench depth; it must sit exactly at the via/trench boundary.

### C118: PE-TEOS cap
![cross-section](../figures/C/C118.svg)
- **Mask:** none.
- **What happens:** A thin PECVD oxide caps the low-k stack.
- **Why:** The cap protects the soft, chemically sensitive low-k during lithography rework, resist strip (oxygen plasma would attack organic SOD), and Cu CMP (it is the CMP stop). It also serves as a hard mask for the dielectric etch.
- **How (typical):** PECVD TEOS + O2 about 350 to 400 °C, about 50 to 100 nm [Xiao].
- **Watch out:** Its higher k adds capacitance; stress mismatch with the soft SOD (cracks).
- **Q&A:**
    1. *Why does an organic low-k need a cap during resist strip?* O2 plasma removes organic resist and would remove or damage an organic low-k film in the same way; the oxide cap shields it.
    2. *Why is the cap partly consumed during Cu CMP?* The barrier polish has finite selectivity; it stops in the cap, which protects the low-k below from the polishing pad and slurry.

### C119: PR coating and baking
![cross-section](../figures/C/C119.svg)
- **Mask:** none.
- **What happens:** BARC and DUV resist on the cap.
- **Why:** Via 1 lithography.
- **How (typical):** Thin DUV resist with BARC [Xiao; Quirk].
- **Watch out:** Resist poisoning: amines from nitride/SiCN or the low-k diffuse into chemically amplified resist and neutralize the acid, so small vias do not open.
- **Q&A:**
    1. *What is resist poisoning in Cu/low-k processes?* Nitrogen-containing species (amines) from the dielectric stack neutralize the photo-acid in chemically amplified resist; features fail to develop. Barrier layers or N-free films prevent it.
    2. *Why is the via resist thin?* Vias are small; thin resist gives better resolution and depth of focus and avoids high aspect-ratio resist holes.

### C120: Mask 10: Via 1
![cross-section](../figures/C/C120.svg)
- **Mask:** Mask 10, Via 1. Dark field: small clear squares at via positions.
- **What happens:** Reticle loaded and aligned to Mask 9 (contacts / W LI).
- **Why:** Defines where Copper 1 connects down to the W plugs and the W local interconnect.
- **How (typical):** Critical overlay to the contact level [Xiao].
- **Watch out:** Overlay; via landing on the edge of a W plug.
- **Q&A:**
    1. *In via-first dual damascene, which pattern is printed first?* The via, then the trench above it.
    2. *Why does the via mask align to the contact level and not to the trench?* The via must land on the W plugs and LI below; the trench mask (C125) is aligned to the via afterwards.

### C121: Alignment and exposure
![cross-section](../figures/C/C121.svg)
- **Mask:** Mask 10.
- **What happens:** Resist exposed at the via holes.
- **Why:** Latent via image.
- **How (typical):** KrF/ArF scanner with OPC [Xiao; Quirk].
- **Watch out:** Small isolated holes: dose latitude and focus.
- **Q&A:**
    1. *Why are vias usually the hardest features to print in the back end?* They are the smallest 2D features with low image contrast.
    2. *Why are vias usually printed slightly larger in the resist than the final size?* The etch transfers with some bias; also larger resist holes open more reliably, and the final via is confined by the trench anyway.

### C122: PEB, development, inspection (+ partial via etch, implied)
![cross-section](../figures/C/C122.svg)
- **Mask:** none (pattern from Mask 10).
- **What happens:** After PEB and development, the via pattern is etched through the cap, the trench-level SOD, the SiC etch stop, and part of the via-level SOD (the *partial via*, implied on the slide). The etch stops in the lower SOD, above the SiC seal.
- **Why the partial via:** The remaining SOD at the via bottom protects the seal layer and the W below during the following resist strip and the trench etch; the via is completed during the trench etch (C128). A full via etch at this point would expose the bottom to all later steps.
- **How (typical):** Fluorocarbon plasma; separate chemistries for oxide cap, SOD (N2/H2 for organic SOD, fluorocarbon for silicate SOD), and SiC; timed partial etch [Xiao; Plummer].
- **Watch out:** Depth control of a timed partial etch, profile bowing in low-k, resist erosion.
- **Today (2020s):** Dual damascene is now mostly trench-first with a TiN metal hard mask, which protects the low-k from resist ash. See [D84](flow-D-gaa-backside.md#d84-low-k-and-tin-hard-mask-v0m1-level), [D91](flow-D-gaa-backside.md#d91-strip-resist-trench-and-via-etch-dual-damascene).
- **Q&A:**
    1. *Why leave part of the dielectric at the via bottom?* It protects the lower SiC seal (and the Cu or W below) during resist strip and trench lithography rework, and it lets the trench etch finish the via without over-etching the bottom.
    2. *What is the main risk of via-first schemes?* Resist (or BARC) filling the deep vias during the trench lithography: incomplete removal leaves "fences" or "crowns" around the via top.

### C123: Strip PR
![cross-section](../figures/C/C123.svg)
- **Mask:** none.
- **What happens:** Resist removed; partial vias stand open in the stack.
- **Why:** Clean surface for the trench lithography.
- **How (typical):** For organic low-k or porous SiCOH: reducing or low-damage plasmas (H2/N2, NH3, or low-temperature downstream O2 where the cap protects the film), then solvent clean; aggressive O2 ashing at high temperature damages the low-k exposed on the via sidewalls (carbon depletion raises k and causes moisture uptake) [Xiao; Wolf].
- **Watch out:** Low-k sidewall damage ("ash damage"), resist residue in vias.
- **Q&A:**
    1. *Which resist strip is safe on Cu/low-k, and which is not?* Safer: H2/N2 or NH3-based reducing plasma, or mild downstream ash, then solvent. Not safe: high-temperature O2 plasma (damages low-k, oxidizes exposed Cu) and piranha (dissolves Cu, attacks low-k).
    2. *What is ash damage of low-k?* Oxygen radicals remove Si-CH3 groups near the exposed surface, turning it into a hydrophilic, higher-k oxide that absorbs water.

### C124: PR coating and baking
![cross-section](../figures/C/C124.svg)
- **Mask:** none.
- **What happens:** Resist (often with a gap-fill BARC) coats the wafer and fills the partial vias.
- **Why:** Trench lithography; the via-fill material protects the via bottom during the trench etch.
- **How (typical):** Gap-filling organic BARC, then DUV resist [Xiao; Quirk].
- **Watch out:** Uneven resist thickness over dense versus isolated vias (focus and CD problems).
- **Q&A:**
    1. *Why does via fill improve the trench lithography?* Without fill the resist thickness varies over open vias, which changes the exposure (swing curve) and trench CD near vias.
    2. *What is a gap-fill BARC?* An organic anti-reflective material that flows into vias and planarizes, giving uniform resist thickness and protecting the via bottom during the trench etch.

### C125: Mask 11: Metal trench 1
![cross-section](../figures/C/C125.svg)
- **Mask:** Mask 11, Metal trench 1. Dark field for positive resist: the trenches (future lines) are clear.
- **What happens:** Reticle loaded and aligned to the Via 1 pattern.
- **Why:** Defines the Copper 1 lines. Note the tone inversion against Flows A and B: there the metal mask was clear field (resist kept over lines); in damascene the resist is opened over the lines.
- **How (typical):** Critical overlay trench-to-via [Xiao].
- **Watch out:** Trench must fully enclose each via.
- **Q&A:**
    1. *Why is a damascene metal mask the inverse tone of a subtractive Al metal mask?* In subtractive Al etching the resist protects the metal lines; in damascene the resist must be open where lines are, because the trench is etched there.
    2. *Why must the trench mask fully enclose the via?* A via extending outside the trench enlarges and gets closer to neighbouring lines, risking shorts and dielectric breakdown.

### C126: Alignment and exposure
![cross-section](../figures/C/C126.svg)
- **Mask:** Mask 11.
- **What happens:** Resist exposed over the trenches.
- **Why:** Latent trench image.
- **How (typical):** KrF/ArF scanner [Xiao].
- **Watch out:** Focus over filled vias, line-end shortening.
- **Q&A:**
    1. *What happens if the trench misaligns relative to the via?* The via may stick out of the line (partially landed), reducing via-to-line contact area and spacing to neighbouring lines.
    2. *Why is the trench lithography more difficult in via-first than on a flat stack?* Via fill may leave thickness variations over vias, shifting the local exposure and trench CD.

### C127: PEB, development, inspection
![cross-section](../figures/C/C127.svg)
- **Mask:** none (pattern from Mask 11).
- **What happens:** Trench openings developed; via fill remains in the vias.
- **Why:** Etch mask for the trench.
- **How (typical):** PEB, TMAH, CD and overlay measurement [Xiao].
- **Watch out:** Resist residue at via tops.
- **Q&A:**
    1. *What overlay is measured after this development?* Trench-to-via overlay.
    2. *Which overlay matters most after this development?* Trench to via (and to the level below); misalignment changes via landing area and spacing.

### C128: Etch trench (and complete via)
![cross-section](../figures/C/C128.svg)
- **Mask:** none (resist from Mask 11).
- **What happens:** The trench is etched through the cap and the upper SOD and stops on the SiC etch stop. In the via regions the etch continues through the remaining lower SOD, and finally the SiC seal at the via bottom is opened to the W.
- **Why:** Forms the trench and finishes the via in one sequence; the SiC stop sets the trench depth.
- **How (typical):** Fluorocarbon (or N2/H2 for organic SOD) main etch, high selectivity to SiC (about 10 to 20); separate SiC "liner removal" etch at the end, with low ion energy to avoid sputtering the underlying metal [Xiao; Plummer].
- **Watch out:** Fences/crowns of via fill, faceting of the via top corners, micro-trenching at the trench floor, low-k sidewall damage, polymer residue.
- **Q&A:**
    1. *Why is the SiC seal at the via bottom opened only at the end?* Until then it protects the metal below from the etch plasma and the oxidizing resist strip; opening it last minimizes exposure of the metal.
    2. *What sets the trench depth here, and what would set it without the SiC etch stop?* The SiC etch stop; without it, etch time (and rate uniformity), which gives larger line-resistance variation.

### C129: Strip PR
![cross-section](../figures/C/C129.svg)
- **Mask:** none.
- **What happens:** Resist and via fill removed; dual-damascene openings (trench + via) are complete.
- **Why:** Clean openings before metallization.
- **How (typical):** As C123 (low-damage strip) plus a post-etch residue clean with a dilute, Cu-compatible chemistry [Xiao].
- **Watch out:** Low-k damage on both trench and via sidewalls now; residue at via bottoms.
- **Q&A:**
    1. *Why is the post-etch clean chemistry different from front-end cleans?* It must remove fluorocarbon polymer without attacking low-k, barrier, or the exposed metal at the via bottom; no SC-1/SC-2/piranha.
    2. *Why is a wet post-etch residue clean needed in addition to the strip?* Fluorocarbon polymer and metal-containing residues remain at via bottoms and sidewalls; a mild, Cu- and low-k-compatible chemistry removes them.

### C130: Argon sputtering clean
![cross-section](../figures/C/C130.svg)
- **Mask:** none.
- **What happens:** In the barrier/seed PVD tool, a short Ar+ sputter clean removes native oxide and residue at the via bottom (here W at level 1).
- **Why:** Low via resistance.
- **How (typical):** RF Ar plasma, removing a few nm; no air break before the barrier [Xiao].
- **Watch out:** Faceting of via corners; at levels where Cu is exposed this step becomes a problem (see C154).
- **Q&A:**
    1. *Why is an Ar sputter clean acceptable at this level but replaced at higher levels?* Here the via bottom is tungsten; sputtered W redeposited on the sidewall is harmless. At higher levels the bottom is Cu, and sputtered Cu on bare low-k sidewalls would diffuse into the dielectric.
    2. *Why can an Ar pre-clean be used on W at the via bottom?* Sputtered W is not a contamination risk for the low-k sidewalls, unlike Cu.

### C131: Ta/TaN barrier PVD
![cross-section](../figures/C/C131.svg)
- **Mask:** none.
- **What happens:** A thin TaN then Ta bilayer lines trenches and vias.
- **Why:** TaN adheres well to the dielectric and blocks Cu diffusion; Ta (alpha phase) adheres well to Cu and has lower resistivity. Together they stop Cu from reaching the dielectric and silicon.
- **How (typical):** Ionized PVD (self-ionized plasma or hollow-cathode magnetron), TaN about 5 to 10 nm and Ta about 10 to 20 nm on the flat; sidewall coverage of about 10 to 30 % [Xiao; Plummer; Wolf].
- **Watch out:** Barrier too thin at the via bottom corners (Cu diffusion) or too thick (raises via resistance, as Ta has ρ of about 150 to 200 µΩ·cm in thin films); overhang at the top (voids in plating).
- **Today (2020s):** The barrier is ALD/PVD TaN of 1 to 2 nm plus a Co or Ru liner; at 10 to 12 nm line width they take a large share of the cross-section. See [D82](flow-D-gaa-backside.md#d82-barrier-and-liner-cu-fill-ecp-anneal).
- **Q&A:**
    1. *Why a bilayer instead of only TaN or only Ta?* TaN adheres to the dielectric and is the better barrier; Ta adheres to Cu and grows Cu with good (111) texture, which helps electromigration.
    2. *A 0.2 µm wide, 0.4 µm tall trench gets 10 nm barrier on each side and bottom. What fraction of the cross-section is barrier?* Barrier area ≈ 2 × 10 × 400 + 10 × 180 = 9800 nm²; total 200 × 400 = 80 000 nm²; about 12 %, which raises effective line resistance accordingly.

### C132: Cu seed PVD
![cross-section](../figures/C/C132.svg)
- **Mask:** none.
- **What happens:** A thin continuous Cu seed layer is sputtered on the barrier.
- **Why:** Electroplating needs a conductive surface that carries current to every trench and via; Ta/TaN is too resistive and plates poorly.
- **How (typical):** Ionized PVD Cu, about 50 to 150 nm on the flat; must be continuous on via sidewalls but without top overhang [Xiao; Plummer].
- **Watch out:** Discontinuous seed (voids at via bottom), overhang closing the opening, seed oxidation before plating (queue time).
- **Q&A:**
    1. *Why must the seed be continuous but thin at the top corners?* Gaps prevent plating there (voids); thick overhangs pinch the opening and trap a void before the feature is filled.
    2. *Why is the seed thin on the field but must be continuous inside vias?* A thick field seed would overhang and pinch the opening; a discontinuous via seed leaves areas that do not plate (voids).

### C133: Bulk Cu electrochemical plating
![cross-section](../figures/C/C133.svg)
- **Mask:** none.
- **What happens:** Copper is electroplated from solution; trenches and vias fill from the bottom up ("superfill"), and a layer of excess Cu (overburden) covers the wafer.
- **Why:** Plating fills high-aspect-ratio features without voids, fast and cheaply; PVD or CVD copper cannot do this reliably.
- **How (typical):** Acid copper sulphate bath (CuSO4 + H2SO4 + Cl⁻) with organic additives: accelerator (for example SPS), suppressor (PEG-type polymer), leveler; current density a few to tens of mA/cm²; overburden about 0.5 to 1.5 µm [Xiao; Plummer; Campbell].
- **Watch out:** Voids and seams, bath additive control, overplating bumps over dense arrays (affects CMP), hydrogen and impurities in the film.
- **Q&A:**
    1. *Explain bottom-up superfill.* Suppressor molecules adsorb fast on the flat field and slow plating there; accelerator accumulates at the feature bottom, and as the bottom area shrinks while filling, its concentration rises, so plating at the bottom accelerates and the feature fills without a void.
    2. *How much charge plates 1 µm of Cu over 1 cm²? (Cu density 8.96 g/cm³, M = 63.5 g/mol, 2 electrons.)* Mass = 8.96×10⁻⁴ g; moles = 1.41×10⁻⁵; charge = 2 × 96485 × 1.41×10⁻⁵ ≈ 2.7 C/cm².

### C134: Copper anneal
![cross-section](../figures/C/C134.svg)
- **Mask:** none.
- **What happens:** A low-temperature anneal; no shape change in the drawing.
- **Why:** As-plated Cu has small grains that grow spontaneously at room temperature over hours to days ("self-annealing"), changing resistance and CMP behaviour. The anneal stabilizes large grains before CMP: lower resistivity, better electromigration, predictable CMP.
- **How (typical):** About 100 to 400 °C (often 150 to 250 °C for tens of minutes, or a short RTP), in forming gas or N2 [Xiao; Plummer].
- **Watch out:** Stress voiding and hillocks if too hot; out-diffusion of plating impurities.
- **Q&A:**
    1. *What is Cu self-annealing?* Room-temperature recrystallization of fine-grained electroplated Cu, driven by stored energy from impurities and defects; resistivity drops by about 10 to 20 % over hours to days.
    2. *What resistivity improvement does annealing plated Cu give?* About 10 to 20 % (for example from about 2.2 to about 1.9 µΩ·cm in wide lines), from grain growth and defect removal.

### C135: Cu, Ta, TaN CMP
![cross-section](../figures/C/C135.svg)
- **Mask:** none.
- **What happens:** CMP removes the Cu overburden, then the Ta/TaN barrier on the field, stopping in the PE-TEOS cap. Copper 1 lines with their vias remain, flush with the cap.
- **Why:** Separates the lines and gives a flat surface for the next level.
- **How (typical):** Multi-step CMP: bulk Cu (high-rate slurry with oxidizer such as H2O2, complexing agent such as glycine, and corrosion inhibitor BTA), soft landing on the barrier, barrier polish with a different slurry, light buff and post-CMP clean (BTA-compatible) [Xiao; Plummer; Campbell]. Low down-force (about 1 to 2 psi) for low-k.
- **Watch out:** Dishing of wide Cu lines, erosion of dense arrays, Cu corrosion, scratches, delamination of weak low-k films, residual barrier causing shorts.
- **Q&A:**
    1. *Why does Cu CMP need a corrosion inhibitor such as BTA?* Oxidizer and complexing agent dissolve copper chemically; BTA forms a protective film on recessed areas so that only the mechanically polished high spots are removed, giving planarization instead of chemical etching.
    2. *Compare the RC of a Cu/low-k line with an Al/USG line of the same geometry: ρ(Cu) = 2.2 µΩ·cm (with barrier), ρ(Al-Cu) = 3.3 µΩ·cm, k = 2.7 versus 4.0.* RC ratio = (2.2/3.3) × (2.7/4.0) ≈ 0.45, roughly half.

---

## Part 10: Copper level 2, trench-first dual damascene (C136 to C157)

### C136: PECVD SiC seal layer
![cross-section](../figures/C/C136.svg)
- **Mask:** none.
- **What happens:** SiC seal deposited directly on the polished Copper 1 and cap.
- **Why:** Now the seal is directly on copper: it caps the Cu top surface (diffusion barrier, oxidation barrier) and is the via etch stop. The Cu/cap interface is the fastest electromigration path in Cu lines, so its quality controls EM lifetime.
- **How (typical):** In-situ NH3 or H2 plasma pre-treatment to reduce Cu oxide, then PECVD SiC/SiCN about 30 to 50 nm [Xiao; Wolf].
- **Watch out:** CuO left under the cap (poor adhesion, EM failures), queue time after CMP (Cu oxidizes in air).
- **Today (2020s):** A selective Co cap on the Cu often comes before the SiCN cap, to improve electromigration. See [D83](flow-D-gaa-backside.md#d83-m0-cmp-and-dielectric-cap).
- **Q&A:**
    1. *Why is the Cu/cap interface important for electromigration?* In damascene Cu, atoms diffuse fastest along the top interface (not grain boundaries); a well-adhered cap slows this diffusion and lengthens EM lifetime.
    2. *Why is an NH3 or H2 plasma pre-treatment done before the SiC seal on Cu?* It reduces the CuO formed after CMP; oxide at the Cu/cap interface weakens adhesion and speeds electromigration.

### C137: SOD coating
![cross-section](../figures/C/C137.svg)
- **Mask:** none.
- **What happens:** Via-level SOD spun on.
- **Why:** As C114, for the Via 2 dielectric.
- **How (typical):** As C114 [Xiao].
- **Watch out:** As C114.
- **Q&A:**
    1. *Why does spin-on planarize better than CVD?* A liquid levels under surface tension before curing, filling low areas; CVD films follow the topography.
    2. *Why is the second-level SOD spin-coated directly on the SiC seal?* The seal protects the Cu below and gives adhesion; the SOD then forms the via-level dielectric of level 2.

### C138: SOD curing
![cross-section](../figures/C/C138.svg)
- **Mask:** none.
- **What happens:** Cure of the via-level SOD; no shape change.
- **Why:** As C115.
- **How (typical):** As C115; the Cu below must not oxidize, so the ambient is strictly oxygen-free [Xiao].
- **Watch out:** Thermal stress on Copper 1 (stress voiding).
- **Q&A:**
    1. *Why do repeated cure steps matter for the lower copper levels?* Each cure is a thermal cycle; the mismatch in thermal expansion between Cu and dielectric causes stress that can open voids in narrow lines and vias.
    2. *How is the cure temperature limited by the copper below?* Above about 400 to 450 °C, Cu stress and stress voiding increase and some low-k films degrade.

### C139: PECVD SiC etch stop
![cross-section](../figures/C/C139.svg)
- **Mask:** none.
- **What happens:** Middle SiC etch stop deposited.
- **Why:** Trench etch stop for level 2 (as C116).
- **How (typical):** As C116 [Xiao].
- **Watch out:** As C116.
- **Q&A:**
    1. *In trench-first, which etch stops on this layer?* The trench etch (C146); the via etch then passes through it (C152).
    2. *Why is the middle SiC thinner than the seal?* It only needs to stop the trench etch, not to block Cu diffusion; thinner means lower effective k.

### C140: SOD coating and curing
![cross-section](../figures/C/C140.svg)
- **Mask:** none.
- **What happens:** Trench-level SOD spun and cured.
- **Why:** As C117.
- **How (typical):** As C117 [Xiao].
- **Watch out:** As C117.
- **Q&A:**
    1. *What limits the total thickness of one spin-on layer?* Cracking during cure (critical thickness from shrinkage stress) and planarity requirements.
    2. *Why cure each SOD layer separately?* Each layer must be crosslinked before the next film is applied, otherwise solvents mix and the stack is unstable.

### C141: PE-TEOS cap
![cross-section](../figures/C/C141.svg)
- **Mask:** none.
- **What happens:** Oxide cap deposited.
- **Why:** As C118.
- **How (typical):** As C118 [Xiao].
- **Watch out:** As C118.
- **Q&A:**
    1. *Which later step uses this cap as stop layer?* Cu CMP (C157).
    2. *Why is the cap needed in trench-first as well?* It protects the low-k during resist strips and rework and serves as the CMP stop, independent of the patterning order.

### C142: PR coating and baking
![cross-section](../figures/C/C142.svg)
- **Mask:** none.
- **What happens:** BARC and resist on the cap.
- **Why:** Trench lithography first (trench-first scheme).
- **How (typical):** As C119 [Xiao].
- **Watch out:** As C119.
- **Q&A:**
    1. *What is the main advantage of trench-first on a flat surface?* The trench, which has the tighter pitch, is printed on a flat stack without vias, giving the best lithography for the most critical pattern.
    2. *Why is the trench resist printed on a flat surface in trench-first?* No vias exist yet; the stack is flat after CMP and spin-on coating.

### C143: Mask 12: Metal trench 2
![cross-section](../figures/C/C143.svg)
- **Mask:** Mask 12, Metal trench 2. Dark field (trenches clear).
- **What happens:** Reticle loaded and aligned to Copper 1 / Via 1.
- **Why:** Defines Copper 2 lines.
- **How (typical):** As C125 [Xiao].
- **Watch out:** Overlay to the level below.
- **Q&A:**
    1. *Is the Via 2 mask printed before or after this mask in trench-first?* After (C149).
    2. *Why is the trench mask dark field?* With positive resist the resist must be removed where trenches are etched; the lines are clear openings on a chrome background.

### C144: Alignment and exposure
![cross-section](../figures/C/C144.svg)
- **Mask:** Mask 12.
- **What happens:** Resist exposed over the trenches.
- **Why:** Latent trench image.
- **How (typical):** As C126 [Xiao].
- **Watch out:** As C126.
- **Q&A:**
    1. *Why is the surface flat here?* The previous level was planarized by Cu CMP and the new stack was spin-coated; no vias are open yet.
    2. *What pitch limits this exposure?* The minimum Cu line pitch of the level (about twice the line width), which sets the resolution needed.

### C145: PEB, development, inspection
![cross-section](../figures/C/C145.svg)
- **Mask:** none (pattern from Mask 12).
- **What happens:** Trench openings developed.
- **Why:** Etch mask.
- **How (typical):** As C127 [Xiao].
- **Watch out:** As C127.
- **Q&A:**
    1. *What is checked before the trench etch?* Trench CD and overlay to the level below.
    2. *Why is CD of the trench important for line resistance?* Line resistance is inversely proportional to the trench width (and depth); CD errors change R directly.

### C146: Etch trench, stop on SiC
![cross-section](../figures/C/C146.svg)
- **Mask:** none (resist from Mask 12).
- **What happens:** Trenches etched through cap and upper SOD, stopping on the middle SiC.
- **Why:** Forms the Copper 2 trenches; the SiC stop sets their depth.
- **How (typical):** As C128 trench step [Xiao].
- **Watch out:** Micro-trenching, low-k sidewall damage.
- **Q&A:**
    1. *What will the via lithography (C148 to C151) have to cope with that trench-first creates?* Resist coating over existing trenches (topography), so the via resist is thicker in trenches and the via must be printed at the bottom of a trench.
    2. *What would happen without the middle SiC etch stop in trench-first?* Trench depth would depend on etch time and rate uniformity, varying line resistance and leaving the via depth uncertain.

### C147: Strip PR
![cross-section](../figures/C/C147.svg)
- **Mask:** none.
- **What happens:** Resist removed; trenches open.
- **Why:** Prepare via lithography.
- **How (typical):** Low-damage strip as C123 [Xiao].
- **Watch out:** Low-k damage on the new trench sidewalls.
- **Q&A:**
    1. *Is Cu exposed during this strip?* No; the SiC etch stop and the SiC seal still cover Copper 1, so an oxidizing ash cannot reach the copper.
    2. *Why is low-k damage during this strip a concern even though Cu is covered?* The new trench sidewalls of low-k are exposed; oxidizing plasmas deplete carbon and raise k there.

### C148: PR coating and baking
![cross-section](../figures/C/C148.svg)
- **Mask:** none.
- **What happens:** Resist coated over the trenched surface, filling the trenches.
- **Why:** Via lithography.
- **How (typical):** Thicker or planarizing resist/BARC to cover trench topography [Xiao].
- **Watch out:** Resist thickness variation between trench and field (focus/dose).
- **Q&A:**
    1. *Why is depth of focus a concern here?* The vias are printed at the bottom of trenches while the reference focus plane is the field surface; the height difference uses up depth of focus.
    2. *What is the challenge for resist thickness here?* The resist fills the trenches and is thicker there than on the field, making exposure and focus at the trench bottom difficult.

### C149: Mask 13: Via 2
![cross-section](../figures/C/C149.svg)
- **Mask:** Mask 13, Via 2. Dark field.
- **What happens:** Reticle loaded and aligned to the Copper 2 trench pattern.
- **Why:** Defines Via 2 inside the trenches.
- **How (typical):** As C120 [Xiao].
- **Watch out:** Via must fall inside the trench.
- **Q&A:**
    1. *Why do the via and trench masks have to be aligned to each other more tightly than to the level below?* A via sticking out of its trench widens the via and reduces spacing to the neighbour line.
    2. *Why must the via fit inside the trench in trench-first?* The via is etched from the trench floor; a misaligned via would cut into the field dielectric outside the line.

### C150: Alignment and exposure
![cross-section](../figures/C/C150.svg)
- **Mask:** Mask 13.
- **What happens:** Resist exposed at the via positions (at the bottom of the trenches).
- **Why:** Latent via image.
- **How (typical):** As C121 [Xiao].
- **Watch out:** Focus at trench bottom.
- **Q&A:**
    1. *How does the scanner handle the topography?* Focus is set by leveling on the wafer surface plus offsets; with large topography the process window shrinks.
    2. *Why may vias be printed as slots across the trench in some flows?* Elongated vias perpendicular to the line tolerate overlay errors, because the trench edges confine the final via size.

### C151: PEB, development, inspection
![cross-section](../figures/C/C151.svg)
- **Mask:** none (pattern from Mask 13).
- **What happens:** Via openings developed at the trench bottoms.
- **Why:** Via etch mask.
- **How (typical):** As C122 without the etch [Xiao].
- **Watch out:** Incomplete opening in thick resist inside trenches.
- **Q&A:**
    1. *Why is development in deep resist more difficult?* The developer must clear a tall, narrow hole; scumming at the bottom is more likely.
    2. *What does an incompletely developed via in a trench cause?* The via is not etched: an open connection between Copper 2 and Copper 1.

### C152: Via 2 etch
![cross-section](../figures/C/C152.svg)
- **Mask:** none (resist from Mask 13).
- **What happens:** The via is etched from the trench floor through the middle SiC, the via-level SOD, and the SiC seal, down to Copper 1.
- **Why:** Opens the connection between Copper 2 and Copper 1.
- **How (typical):** SiC open, SOD etch, then low-energy SiC seal removal; the seal opening is the last step to limit Cu exposure [Xiao; Plummer].
- **Watch out:** Sputtering of Cu from the via bottom onto the sidewalls during over-etch (Cu contamination of low-k), CuFx/CuOx formation at the bottom.
- **Q&A:**
    1. *Why must the SiC seal etch use low ion energy?* Energetic ions sputter Cu from the exposed bottom onto the unprotected low-k sidewalls, where it diffuses into the dielectric.
    2. *Why is the SiC seal opened last?* To keep Copper 1 covered during the long dielectric etch and to minimize Cu exposure to plasma.

### C153: Strip PR
![cross-section](../figures/C/C153.svg)
- **Mask:** none.
- **What happens:** Resist removed; dual-damascene openings complete with Copper 1 exposed at via bottoms.
- **Why:** Prepare metallization.
- **How (typical):** Reducing (H2/N2, NH3) plasma or solvent strip; **no oxygen ash** at high temperature now, because bare Cu would oxidize [Xiao; Wolf].
- **Watch out:** Cu oxidation at the via bottom, low-k damage.
- **Q&A:**
    1. *Name one resist strip method that is safe with Cu exposed at via bottoms and one that is not.* Safe: H2/N2 or NH3 reducing plasma followed by a Cu-compatible solvent clean. Not safe: hot O2 plasma (oxidizes Cu) or piranha / SC-1 (dissolve Cu).
    2. *Why can the strip after a via etch to Cu not use hot O2?* Copper 1 is exposed at the via bottoms and would oxidize, increasing via resistance and causing reliability problems.

### C154: Hydrogen plasma clean
![cross-section](../figures/C/C154.svg)
- **Mask:** none.
- **What happens:** A hydrogen-based plasma in the PVD tool reduces copper oxide at the via bottoms to metallic Cu and removes polymer residue, before the barrier is deposited.
- **Why H2 instead of Ar for Cu/low-k:**
    - Ar+ sputtering physically knocks Cu atoms from the via bottom; they redeposit on the via sidewalls, where no barrier exists yet, and later diffuse into the low-k (leakage, time-dependent dielectric breakdown);
    - Ar bombardment damages and densifies porous low-k and facets the via corners;
    - H2 removes CuOx chemically (CuO + H2 → Cu + H2O) with very little physical sputtering, leaving a clean, oxide-free Cu surface for low via resistance.
- **How (typical):** Remote or inductively coupled H2 (often H2/He) plasma, about 200 to 300 °C, short duration [Xiao; Wolf].
- **Watch out:** Hydrogen damage to some low-k films (Si-H formation), incomplete reduction, temperature limits.
- **Q&A:**
    1. *Explain in two sentences why a sputter clean contaminates a Cu/low-k via but not a W via.* Ar sputtering transfers Cu from the bottom to the bare low-k sidewalls, and Cu diffuses fast into dielectrics. W does not diffuse into the dielectric, so redeposited W is harmless.
    2. *Write the reduction reaction.* CuO + H2 → Cu + H2O (and Cu2O + H2 → 2 Cu + H2O).

### C155a: Ta/TaN barrier PVD
![cross-section](../figures/C/C155a.svg)
- **Mask:** none.
- **What happens:** TaN/Ta bilayer deposited in trenches and vias, now landing on Copper 1.
- **Why:** As C131; at the via bottom the barrier sits between Copper 2 and Copper 1 (adds via resistance but blocks interdiffusion and provides EM blocking boundary).
- **How (typical):** Ionized PVD; some flows add a re-sputter step that thins the barrier at the via bottom to lower via resistance [Xiao; Wolf].
- **Watch out:** Barrier too thick at via bottom (resistance), too thin on sidewalls.
- **Q&A:**
    1. *Why do some flows thin the barrier at the via bottom by resputtering?* The via-bottom barrier adds series resistance in every via; thinning it there while keeping the sidewalls covered lowers via resistance.
    2. *What is the role of the Ta layer at the via bottom?* It separates Copper 2 from Copper 1, blocks interdiffusion, and acts as a blocking boundary for electromigration in the via.

### C155b: Cu seed PVD
![cross-section](../figures/C/C155b.svg)
- **Mask:** none.
- **What happens:** Cu seed on the barrier.
- **Why:** As C132.
- **How (typical):** As C132 [Xiao].
- **Watch out:** As C132.
- **Q&A:**
    1. *What happens if the seed oxidizes before plating?* The plating starts unevenly or dissolves thin seed in the acid bath; voids form. Queue time is limited.
    2. *Why is the seed deposited without air break after the barrier?* Air would oxidize the Ta surface and the seed would adhere poorly; adhesion is critical for EM and CMP.

### C156a: Bulk Cu ECP
![cross-section](../figures/C/C156a.svg)
- **Mask:** none.
- **What happens:** Electroplating fills the Copper 2 trenches and Via 2 with overburden.
- **Why:** As C133.
- **How (typical):** As C133 [Xiao].
- **Watch out:** As C133.
- **Q&A:**
    1. *What does the leveler additive do?* It suppresses plating over dense, already-filled features so the overburden stays flat ("momentum plating" bumps are reduced), which helps CMP.
    2. *Why is the overburden required?* Plating must completely fill every feature; the excess is later removed by CMP to give a flat surface.

### C156b: Copper anneal
![cross-section](../figures/C/C156b.svg)
- **Mask:** none.
- **What happens:** Grain-growth anneal; no shape change.
- **Why:** As C134.
- **How (typical):** As C134 [Xiao].
- **Watch out:** Stress voids in lower levels.
- **Q&A:**
    1. *Why anneal before CMP instead of after?* Grain growth after CMP would change line resistance and could cause surface roughness; stable grains polish more uniformly.
    2. *What can happen if the anneal is skipped?* Grain growth continues at room temperature after CMP, changing resistance and causing surface roughness and stress.

### C157: Cu, Ta, TaN CMP (Copper 2)
![cross-section](../figures/C/C157.svg)
- **Mask:** none.
- **What happens:** Overburden and field barrier removed; Copper 2 with Via 2 remains.
- **Why:** As C135.
- **How (typical):** As C135 [Xiao].
- **Watch out:** Cumulative topography from lower levels; low-k delamination risk grows with each level.
- **Q&A:**
    1. *Compare via-first (level 1) and trench-first (level 2) in one sentence each.* Via-first prints the critical via on a flat surface but must fill vias with resist for the trench step; trench-first prints the dense trench on a flat surface but must print vias inside trenches.
    2. *Why is a buff step used after barrier CMP?* It removes scratches and residual slurry particles and improves surface finish before the cap deposition.

---

## Part 11: Copper level 3, embedded via hard mask (C158 to C171a)

### C158: PECVD SiC seal, SOD coating and curing
![cross-section](../figures/C/C158.svg)
- **Mask:** none.
- **What happens:** SiC seal on Copper 2, then the via-level SOD is spun and cured.
- **Why:** As C136 to C138; this level only builds the lower half of the stack before the via pattern is stored.
- **How (typical):** As C136 and C114/C115 [Xiao].
- **Watch out:** As before.
- **Q&A:**
    1. *Why is the stack built only halfway here?* The via pattern will be etched into the middle SiC layer (embedded hard mask) before the upper SOD is applied.
    2. *Why is only the lower half of the level-3 stack built in this step?* The via pattern must be transferred into the middle SiC before the upper SOD covers it (embedded hard mask).

### C159: PECVD SiC etch stop
![cross-section](../figures/C/C159.svg)
- **Mask:** none.
- **What happens:** The middle SiC layer is deposited on the via-level SOD.
- **Why:** It will become the embedded via hard mask (and the trench etch stop).
- **How (typical):** As C116 [Xiao].
- **Watch out:** Thickness must survive the later trench over-etch.
- **Q&A:**
    1. *What two jobs does this SiC layer have in level 3?* Trench etch stop and hard mask carrying the via pattern.
    2. *What thickness consideration applies to this SiC?* It must survive the later dielectric etch as a hard mask without eroding, but thicker SiC raises k-effective.

### C160: PR coating and baking
![cross-section](../figures/C/C160.svg)
- **Mask:** none.
- **What happens:** Resist on the thin SiC layer.
- **Why:** Via 3 lithography on a flat, thin stack.
- **How (typical):** Thin DUV resist, BARC [Xiao].
- **Watch out:** Resist poisoning from SiCN.
- **Q&A:**
    1. *Why is this via lithography easier than in level 2?* It is done on a flat surface just above the via level, without trenches or deep holes.
    2. *Why is this coating on a flat, thin stack an advantage?* Uniform resist thickness and full depth of focus for the critical vias.

### C161: Mask 14: Via 3
![cross-section](../figures/C/C161.svg)
- **Mask:** Mask 14, Via 3. Dark field.
- **What happens:** Reticle loaded and aligned to Copper 2.
- **Why:** Defines Via 3.
- **How (typical):** As C120 [Xiao].
- **Watch out:** Overlay to Copper 2.
- **Q&A:**
    1. *Which level does Mask 14 align to?* Copper 2 (the lines the vias must land on).
    2. *How is Mask 14 aligned to Copper 2?* Using alignment marks in the Copper 2 level, seen through the thin SiC and SOD.

### C162: Alignment and exposure
![cross-section](../figures/C/C162.svg)
- **Mask:** Mask 14.
- **What happens:** Resist exposed at the via positions.
- **Why:** Latent via image.
- **How (typical):** As C121 [Xiao].
- **Watch out:** As C121.
- **Q&A:**
    1. *Why is the depth of focus better here than in C150?* The surface is flat and the resist is thin and uniform.
    2. *What sets the final via size in the embedded scheme?* The intersection of the SiC opening and the trench opening, plus etch bias.

### C163a: PEB, development, inspection
![cross-section](../figures/C/C163a.svg)
- **Mask:** none (pattern from Mask 14).
- **What happens:** Via openings developed in the resist down to the SiC.
- **Why:** Mask for the SiC-only etch.
- **How (typical):** As C122 without the etch [Xiao].
- **Watch out:** As C122.
- **Note on the slides:** two steps are numbered 163 and two 164 on the slides; this page uses C163a, C164a, C163b, C164b in process order.
- **Q&A:**
    1. *What is unusual about the etch that follows?* It etches only the thin SiC, not the low-k below.
    2. *What is inspected before the SiC-only etch?* Via CD and overlay to Copper 2.

### C164a: Etch SiC only (embedded via hard mask)
![cross-section](../figures/C/C164a.svg)
- **Mask:** none (resist from Mask 14).
- **What happens:** A short etch opens the via pattern in the middle SiC layer only, stopping in (or on) the via-level SOD.
- **Why:** The via pattern is now stored in the SiC, buried under the next layers; it will be transferred into the via-level SOD during the single trench etch (C169).
- **How (typical):** Fluorocarbon/O2 SiC etch with selectivity to SOD, short over-etch [Xiao; Plummer].
- **Watch out:** Over-etch into the SOD (via depth error), SiC opening CD.
- **Q&A:**
    1. *What does "embedded" or "buried" hard mask mean?* A patterned hard-mask layer that remains inside the dielectric stack and acts as a mask during a later etch from above.
    2. *Why must the SiC-only etch stop quickly on the SOD?* Etching into the via-level SOD would change the via depth and damage the dielectric before the main etch.

### C163b: Strip PR
![cross-section](../figures/C/C163b.svg)
- **Mask:** none.
- **What happens:** Resist removed; the SiC with via holes remains.
- **Why:** The upper SOD must be coated on a clean surface.
- **How (typical):** Low-damage strip (as C123); the via-level SOD is exposed only in the small via holes [Xiao].
- **Watch out:** Damage to the SOD exposed in the via holes.
- **Q&A:**
    1. *Why is the strip relatively safe here?* Only small via areas of SOD are exposed; the rest is covered by SiC.
    2. *Why does a short low-damage strip suffice here?* Only the resist on the SiC is removed; little low-k is exposed (only inside the small SiC holes).

### C164b: SOD coating and curing, PE-TEOS cap
![cross-section](../figures/C/C164b.svg)
- **Mask:** none.
- **What happens:** The trench-level SOD is spun on (it fills the small holes in the SiC), cured, and capped with PE-TEOS.
- **Why:** Completes the level-3 stack with the via pattern buried inside.
- **How (typical):** As C117 and C118 [Xiao].
- **Watch out:** Planarization over the SiC holes; adhesion SOD on SiC.
- **Q&A:**
    1. *Why does the SOD filling the SiC holes not matter?* It is the same low-k material as below; the trench etch removes it together with the via dielectric.
    2. *Why does the trench-level SOD fill the SiC holes without problems?* It is the same low-k material; the later etch removes it together with the via-level SOD below.

### C165: PR coating and baking
![cross-section](../figures/C/C165.svg)
- **Mask:** none.
- **What happens:** Resist on the flat cap.
- **Why:** Trench 3 lithography on a flat surface.
- **How (typical):** As C142 [Xiao].
- **Watch out:** As C142.
- **Q&A:**
    1. *In this scheme, how many lithography steps are done on a flat surface?* Both (via and trench), the main advantage of the embedded hard mask.
    2. *What makes this the second flat-surface lithography of level 3?* The upper SOD and cap are planar; no trenches or vias have been etched into them.

### C166: Mask 15: Metal trench 3
![cross-section](../figures/C/C166.svg)
- **Mask:** Mask 15, Metal trench 3. Dark field (trenches clear).
- **What happens:** Reticle loaded and aligned to the Via 3 pattern in the buried SiC (via alignment marks).
- **Why:** Defines Copper 3 lines.
- **How (typical):** As C143 [Xiao].
- **Watch out:** Overlay to the buried via pattern (marks are seen through the stack).
- **Q&A:**
    1. *What happens to the part of a SiC via hole that lies outside a trench (misalignment)?* That part is not etched, because the upper SOD and resist protect it; the via becomes smaller, i.e. self-aligned to the trench.
    2. *Why is the trench mask aligned to the buried via pattern?* The trench must overlap the SiC holes so that the vias open; marks from the via layer are used.

### C167: Alignment and exposure
![cross-section](../figures/C/C167.svg)
- **Mask:** Mask 15.
- **What happens:** Resist exposed over the trenches.
- **Why:** Latent trench image.
- **How (typical):** As C144 [Xiao].
- **Watch out:** As C144.
- **Q&A:**
    1. *What makes this the "self-aligned" dual damascene?* The via that results is the intersection of the trench opening and the SiC hole; it cannot extend outside the trench.
    2. *What happens if the trench misaligns by half a via width?* The via becomes narrower (only the overlapping part opens), increasing via resistance, but it cannot extend outside the trench.

### C168: PEB, development, inspection
![cross-section](../figures/C/C168.svg)
- **Mask:** none (pattern from Mask 15).
- **What happens:** Trench openings developed.
- **Why:** Etch mask for the single dielectric etch.
- **How (typical):** As C145 [Xiao].
- **Watch out:** As C145.
- **Q&A:**
    1. *Which layer will define the via in the next etch, the resist or the SiC?* The SiC hard mask (inside the trench area).
    2. *Why is no via fill material needed in this scheme?* No vias are open in the stack during trench lithography; the via pattern is buried under the upper SOD.

### C169: Dielectric etch (trench + via in one etch through the embedded SiC hard mask)
![cross-section](../figures/C/C169.svg)
- **Mask:** none (resist from Mask 15 + embedded SiC).
- **What happens:** One dielectric etch goes through the cap and upper SOD in the trench openings. Where it reaches the SiC, it stops (trench floor). Where the SiC has a hole, the etch continues through the via-level SOD down to the SiC seal, which is then opened to Copper 2. Trench and via form in one etch.
- **Why (self-aligned dual damascene):** Both lithography steps are done on flat surfaces, no resist ever has to fill vias, and the via is automatically confined within the trench. Disadvantages: the SiC must have high selectivity, via CD depends on the SiC opening and the trench edge, and the via-level SOD under the SiC holes is etched through a narrow aperture from above.
- **How (typical):** Fluorocarbon (or N2/H2 for organic SOD) etch with high selectivity SOD:SiC (above about 10 to 20); then a low-energy SiC seal open [Xiao; Plummer].
- **Watch out:** SiC hard mask erosion (via widening, faceting), via etch stop in narrow holes, low-k damage.
- **Q&A:**
    1. *List the three dual-damascene schemes used in this flow and one advantage of each.* Via first (level 1, 4, 5): critical via printed on a flat surface. Trench first (level 2): critical trench printed on a flat surface. Embedded via hard mask (level 3): both printed on flat surfaces and the via is self-aligned to the trench.
    2. *What limits the embedded-hard-mask scheme?* It needs a thick, highly selective etch stop (higher k-effective) and tight control of the etch through the small SiC openings.

### C170: Strip PR
![cross-section](../figures/C/C170.svg)
- **Mask:** none.
- **What happens:** Resist removed; Copper 2 exposed at via bottoms.
- **Why:** Prepare metallization.
- **How (typical):** Reducing plasma or solvent, as C153 (Cu exposed) [Xiao].
- **Watch out:** As C153.
- **Q&A:**
    1. *Why is the strip after this etch more critical than after C146?* Here Copper 2 is already exposed at the via bottoms; oxidizing chemistries would attack it.
    2. *Which strip chemistries are acceptable here?* Reducing plasmas (H2/N2, NH3) or solvents; not O2 plasma (Cu oxidation, low-k damage) and not piranha.

### C171: Hydrogen plasma clean
![cross-section](../figures/C/C171.svg)
- **Mask:** none.
- **What happens:** H2 plasma reduces CuOx at the via bottoms.
- **Why:** As C154 (no Ar sputter on Cu/low-k).
- **How (typical):** As C154 [Xiao].
- **Watch out:** As C154.
- **Q&A:**
    1. *What would an Ar pre-clean do here?* Sputter Copper 2 onto the bare low-k via sidewalls before the barrier exists (leakage, TDDB), and damage the low-k.
    2. *What residue besides CuO does the H2 plasma remove?* Fluorocarbon polymer and other organic residues at the via bottom and sidewalls.

### C171a: Ta/TaN, Cu seed, ECP, anneal, CMP: Copper 3 (implied step)
![cross-section](../figures/C/C171a.svg)
- **Mask:** none. *Implied:* the slides go from the clean directly to the next stack; the metallization is physically required.
- **What happens:** Barrier, seed, electroplating, anneal, and CMP as for Copper 2 (C155a to C157): Copper 3 lines and Via 3 are formed.
- **Why:** Without metallization the openings would be empty; every later level would have no connection to Copper 2.
- **How (typical):** As C155a to C157 [Xiao].
- **Watch out:** As C155a to C157.
- **Q&A:**
    1. *Write the five sub-steps of one Cu metallization in order.* Barrier (TaN/Ta PVD), Cu seed (PVD), bulk Cu electroplating, anneal, Cu + barrier CMP.
    2. *How many separate tools does one Cu metallization visit?* At least four: PVD (pre-clean, barrier, seed), plating, anneal furnace or RTP, and CMP with post-CMP clean.

---

## Part 12: Copper levels 4 and 5, via first (C172 to C186)

The slides compress these two levels: each lithography loop is one step ("PR coating, A&E, PEB, development"), and the metallization is one step. The figures show the mask above the wafer in the litho steps and in the etch steps. Levels 4 and 5 are semi-global and global wiring: wider lines and vias, larger pitch (drawn wider here).

### C172: SiC, SOD, SiC, SOD, PE-TEOS stack
![cross-section](../figures/C/C172.svg)
- **Mask:** none.
- **What happens:** The full level-4 stack is built on Copper 3: SiC seal, via-level SOD (cured), SiC etch stop, trench-level SOD (cured), PE-TEOS cap.
- **Why:** Dielectric for Via 4 and Copper 4 (as C113 to C118).
- **How (typical):** As C113 to C118; upper levels often use thicker dielectrics (and sometimes higher-k, stronger films such as FSG or USG at the top levels for mechanical strength) [Xiao; Wolf].
- **Watch out:** Accumulated stress in the stack; low-k cracking risk rises with the number of levels.
- **Q&A:**
    1. *Why do many processes use stronger (higher-k) dielectrics in the top metal levels?* Top levels have wide, long lines where capacitance matters less relative to resistance, and they must survive packaging stress (wire bonding, bump forces); stronger films reduce cracking.
    2. *How many separate depositions build this stack?* Five: SiC seal, SOD (+ cure), SiC etch stop, SOD (+ cure), PE-TEOS cap.

### C173: PR coating, A&E, PEB, development (Via 4)
![cross-section](../figures/C/C173.svg)
- **Mask:** Mask 16* (Via 4), dark field. The slides do not number masks beyond 15; numbering continues here.
- **What happens:** One complete lithography loop: resist coated, Via 4 reticle aligned and exposed, PEB, development. Via openings in the resist.
- **Why:** Via-first patterning of level 4.
- **How (typical):** As C119 to C122 (without the partial etch); larger vias, so less critical [Xiao].
- **Watch out:** Overlay to Copper 3.
- **Q&A:**
    1. *Why are upper-level vias larger?* They carry more current and connect wider lines; larger vias also lower resistance and electromigration risk.
    2. *Why are upper-level masks often less critical than levels 1 to 3?* Upper levels have larger pitch and larger vias, so resolution and overlay requirements relax.

### C174: Via 4 etch
![cross-section](../figures/C/C174.svg)
- **Mask:** none (resist from Mask 16*).
- **What happens:** The via is etched through cap, upper SOD, middle SiC, and lower SOD, stopping on the SiC seal (full via first; the seal stays closed).
- **Why:** The seal protects Copper 3 until the end of the trench etch.
- **How (typical):** Multi-step fluorocarbon etch, stop on seal SiC [Xiao; Plummer].
- **Watch out:** Seal punch-through (Cu exposed too early), profile bowing.
- **Q&A:**
    1. *How does this differ from the partial via of level 1?* Here the via is etched all the way down to the seal; in level 1 it stopped partway in the lower SOD.
    2. *Why does this full via etch stop on the seal and not on the Cu?* Keeping the seal intact protects Copper 3 from the trench lithography and etch steps that follow.

### C175: Strip PR
![cross-section](../figures/C/C175.svg)
- **Mask:** none.
- **What happens:** Resist removed; deep vias open, Copper 3 still covered by the seal.
- **Why:** Prepare trench lithography.
- **How (typical):** Low-damage strip; oxygen-containing strips are tolerable for Cu here because the seal still covers it, but low-k sidewalls still need protection [Xiao].
- **Watch out:** Low-k damage on via sidewalls.
- **Q&A:**
    1. *Is Copper 3 at risk during this strip?* Not directly; the SiC seal still covers it.
    2. *What protects the via bottom during this strip?* The SiC seal, which still covers Copper 3.

### C176: PR coating, A&E, PEB, development (Trench 4)
![cross-section](../figures/C/C176.svg)
- **Mask:** Mask 17* (Metal trench 4), dark field (trenches clear).
- **What happens:** One lithography loop: resist (with via fill) coated, trench reticle aligned and exposed, PEB, development.
- **Why:** Trench pattern for Copper 4.
- **How (typical):** As C124 to C127 [Xiao].
- **Watch out:** Via-fill uniformity, fences.
- **Q&A:**
    1. *What prevents the trench etch from deepening the via further into the seal?* The via fill (BARC/resist) in the via, which is removed together with the trench etch, and the seal's selectivity.
    2. *Why is via fill needed in this full via-first level?* Deep open vias would make the resist thickness uneven and the trench etch would attack the via bottom; fill material evens the surface and protects the bottom.

### C177: Etch trench
![cross-section](../figures/C/C177.svg)
- **Mask:** none (resist from Mask 17*).
- **What happens:** Trenches etched through cap and upper SOD, stopping on the middle SiC; then the SiC seal at the via bottoms is opened to Copper 3.
- **Why:** Completes the dual-damascene openings of level 4.
- **How (typical):** As C128 [Xiao].
- **Watch out:** Fences, faceting, Cu sputtering at the seal opening.
- **Q&A:**
    1. *In what order are the layers opened in this level?* Via (cap, SOD, SiC, SOD) first, then trench (cap, SOD) and finally the seal at the via bottom.
    2. *What defect can the via fill cause after the trench etch?* Fences or crowns: ridges of dielectric left around the via top where the fill material shielded it.

### C178a: Strip PR / hydrogen plasma clean
![cross-section](../figures/C/C178a.svg)
- **Mask:** none.
- **What happens:** Resist removed (Cu-compatible strip), then H2 plasma reduces CuOx at the via bottoms.
- **Why:** As C153 and C154.
- **How (typical):** Reducing plasma strip + H2 pre-clean in the PVD tool [Xiao; Wolf].
- **Watch out:** As C153/C154.
- **Note on the slides:** steps 178 and 179 appear twice on the slides; this page uses C178a/C179a for level 4 and C178b/C179b for level 5.
- **Q&A:**
    1. *Why combine the resist strip and the pre-clean here?* Both must avoid oxidizing or sputtering the now-exposed Copper 3; reducing chemistry does both jobs.
    2. *Why must the hydrogen clean follow the strip without long delay?* Exposed Cu reoxidizes in air; the clean is done in the PVD tool immediately before the barrier.

### C179a: Cu, Ta, TaN deposition and CMP: Copper 4
![cross-section](../figures/C/C179a.svg)
- **Mask:** none.
- **What happens:** TaN/Ta barrier, Cu seed, plating, anneal, and CMP: Copper 4 lines and Via 4.
- **Why:** As C155a to C157.
- **How (typical):** As C155a to C157; thicker Cu for the wider level [Xiao].
- **Watch out:** CMP dishing on wide lines (dummy fill and slotting rules in the layout).
- **Q&A:**
    1. *What layout rule limits dishing of very wide Cu lines?* Maximum width (wide lines are slotted) and minimum metal density (dummy fill).
    2. *Why are level-4 Cu lines thicker than level-1 lines?* Semi-global wires are long; thicker lines lower resistance and RC delay over long distances.

### C178b: SiC, SOD, SiC, SOD, PE-TEOS
![cross-section](../figures/C/C178b.svg)
- **Mask:** none.
- **What happens:** Level-5 dielectric stack on Copper 4.
- **Why:** Dielectric for Via 5 and Copper 5 (top metal).
- **How (typical):** As C172 [Xiao].
- **Watch out:** As C172.
- **Q&A:**
    1. *How many SiC layers does the finished Cu stack contain?* Two per level (seal + etch stop) for five levels: ten, plus the first nitride layer of the passivation over Copper 5.
    2. *What is special about the level-5 stack in many processes?* It is often thicker and may use stronger dielectrics to survive bumping and packaging stress.

### C179b: PR coating, A&E, PEB, development (Via 5)
![cross-section](../figures/C/C179b.svg)
- **Mask:** Mask 18* (Via 5), dark field.
- **What happens:** Via 5 lithography loop.
- **Why:** Via-first level 5.
- **How (typical):** As C173 [Xiao].
- **Watch out:** As C173.
- **Q&A:**
    1. *Why do top-level vias often come in arrays (several vias per connection)?* Redundancy against a single failed via and lower resistance and current density for power lines.
    2. *Why are via arrays common at the top level?* Redundancy and lower resistance and current density for power connections.

### C180: Etch Via 5
![cross-section](../figures/C/C180.svg)
- **Mask:** none (resist from Mask 18*).
- **What happens:** Via etched down to the SiC seal on Copper 4.
- **Why:** As C174.
- **How (typical):** As C174 [Xiao].
- **Watch out:** As C174.
- **Q&A:**
    1. *What is "via poisoning" in low-k stacks?* Outgassing of moisture or solvents from the dielectric into the via during metallization, giving poor barrier adhesion and high via resistance; a degas bake in the PVD tool reduces it.
    2. *What is the aspect ratio of a 0.8 µm via through 0.8 µm of dielectric?* 1.0, much easier to fill than lower-level vias.

### C181: Strip PR
![cross-section](../figures/C/C181.svg)
- **Mask:** none.
- **What happens:** Resist removed.
- **Why:** As C175.
- **How (typical):** As C175 [Xiao].
- **Watch out:** As C175.
- **Q&A:**
    1. *Why is a degas step done before barrier deposition in low-k stacks?* To drive out moisture absorbed by the porous dielectric during wet cleans; otherwise it outgasses during PVD and degrades the barrier.
    2. *Why is degassing important before metallization in upper levels?* The accumulated low-k stack holds more absorbed moisture; outgassing during PVD would degrade the barrier.

### C182: PR coating, A&E, PEB, development (Trench 5)
![cross-section](../figures/C/C182.svg)
- **Mask:** Mask 19* (Metal trench 5), dark field.
- **What happens:** Trench 5 lithography loop; the trenches include the large bump pad.
- **Why:** Top metal: global power lines, clocks, and pads.
- **How (typical):** As C176 [Xiao].
- **Watch out:** Very wide trenches (pad) dish in CMP.
- **Q&A:**
    1. *Why is the top metal often much thicker (for example 1 to 3 µm in later nodes)?* Low resistance for power distribution and long global wires.
    2. *Why is the bump pad drawn as a wide trench?* The pad must be large (tens of µm) to carry the bump; it is formed in the top Cu level as a wide damascene feature.

### C183: Dielectric etch
![cross-section](../figures/C/C183.svg)
- **Mask:** none (resist from Mask 19*).
- **What happens:** Trench etch stopping on SiC, then seal opened at the Via 5 bottoms.
- **Why:** As C177.
- **How (typical):** As C177 [Xiao].
- **Watch out:** As C177.
- **Q&A:**
    1. *Why can loading effects be large on the top level?* Pattern density differs strongly (large pads next to narrow lines), changing local etch rates.
    2. *Why do wide pads tend to dish in CMP?* The polishing pad bends into the wide soft Cu area and keeps removing Cu after the cap level is reached.

### C184: Strip PR
![cross-section](../figures/C/C184.svg)
- **Mask:** none.
- **What happens:** Resist removed; Copper 4 exposed at Via 5 bottoms.
- **Why:** Prepare metallization.
- **How (typical):** Reducing strip (Cu exposed) [Xiao].
- **Watch out:** Cu oxidation.
- **Q&A:**
    1. *Name the safe and unsafe resist strips for this step.* Safe: H2/N2 or NH3 plasma, Cu-compatible solvent. Unsafe: hot O2 ash, piranha, SC-1.
    2. *What happens to Copper 4 during this strip if oxygen is used?* It oxidizes at the via bottoms, increasing via resistance.

### C185: Hydrogen plasma clean
![cross-section](../figures/C/C185.svg)
- **Mask:** none.
- **What happens:** H2 plasma reduces CuOx at Via 5 bottoms.
- **Why:** As C154.
- **How (typical):** As C154 [Xiao].
- **Watch out:** As C154.
- **Q&A:**
    1. *Give the two physical reasons to avoid Ar sputtering here.* Cu resputtering onto bare low-k sidewalls (diffusion, leakage) and ion damage to low-k.
    2. *Is H2 plasma also safe for the PE-TEOS cap?* Yes; hydrogen does not etch SiO2 significantly at these conditions.

### C186: Ta/TaN, Cu seed, ECP, anneal, CMP: Copper 5
![cross-section](../figures/C/C186.svg)
- **Mask:** none.
- **What happens:** Metallization and CMP of the top level: Copper 5 lines and the Copper 5 bump pad.
- **Why:** Top metal and the pad for the solder bump.
- **How (typical):** As C179a [Xiao]. Many processes then add an aluminium pad layer over the top Cu for probing and wire bonding (Cu oxidizes and is soft to probe); this flow bumps directly on Cu with a Cr/Cu/Au UBM.
- **Watch out:** Dishing of the wide pad.
- **Note on the slides:** the slide mislabels this step "Strip PR"; it is the Copper 5 metallization.
- **Today (2020s):** Chips now have about 15 or more Cu levels, and at 2 nm class the power grid moves to the back of the wafer. See [D95](flow-D-gaa-backside.md#d95-upper-metal-levels-m3-and-above), [D111](flow-D-gaa-backside.md#d111-barrier-cu-fill-cmp-backside-power-rails), [D112](flow-D-gaa-backside.md#d112-backside-upper-metal-bm1-thick-power-grid).
- **Q&A:**
    1. *Why do many Cu processes put an Al layer on top of the Cu pads?* Exposed Cu oxidizes and corrodes and is hard to wire-bond reliably; Al forms a protective native oxide and is the established bonding/probing metal.
    2. *Count the masks of Flow C up to here.* Mask 0 to Mask 15 (16 masks) plus Masks 16* to 19*: 20 masks.

---

## Part 13: Passivation, polyimide, and C4 solder bump (C187 to C200)

### C187: PECVD passivation: nitride, PSG, nitride
![cross-section](../figures/C/C187.svg)
- **Mask:** none.
- **What happens:** Three PECVD films cover Copper 5: nitride, PSG, nitride.
- **Why:**
    - first nitride: caps Copper 5 (Cu diffusion and oxidation barrier, like the SiC seals);
    - PSG: stress buffer between the two hard nitrides, and P getters mobile ions;
    - top nitride: moisture and ion barrier, scratch protection.
- **How (typical):** PECVD at about 350 to 400 °C; nitride about 50 to 100 nm, PSG about 0.3 to 0.5 µm, nitride about 0.5 to 1 µm [Xiao; Quirk].
- **Watch out:** Cracking (stress), Cu oxidation before the first nitride (pre-treatment needed), pinholes.
- **Today (2020s):** Still SiN + polyimide; with backside power the passivation and bumps are on the back. See [D113](flow-D-gaa-backside.md#d113-passivation-sin-and-polyimide).
- **Q&A:**
    1. *Why is the first passivation layer nitride and not PSG?* The Cu surface needs a diffusion and oxidation barrier directly in contact; PSG does not block Cu.
    2. *Why are three passivation layers used instead of one thick nitride?* A single thick nitride has high stress and can crack; the PSG buffers stress between two thinner nitrides while the bottom nitride caps Cu.

### C188: PR coating, A&E, PEB, development (pad)
![cross-section](../figures/C/C188.svg)
- **Mask:** Mask 20* (bonding pad / passivation opening), dark field.
- **What happens:** One lithography loop opening the resist over the bump pad.
- **Why:** Defines the pad opening.
- **How (typical):** Thick i-line or DUV resist (non-critical) [Xiao].
- **Watch out:** Resist coverage of passivation steps.
- **Q&A:**
    1. *Why is the pad opening smaller than the Cu pad?* The passivation must overlap the pad edge to seal the Cu edges and the barrier.
    2. *Why is this mask not critical?* Pad openings are tens of µm wide; overlay of a few µm is acceptable.

### C189: Etch passivation layers
![cross-section](../figures/C/C189.svg)
- **Mask:** none (resist from Mask 20*).
- **What happens:** Nitride, PSG, and nitride over the pad are etched down to Copper 5.
- **Why:** Opens the pad for the bump.
- **How (typical):** Fluorocarbon/O2 plasma, low-energy final step on Cu [Xiao].
- **Watch out:** Cu oxidation and fluorination at the pad surface, residues.
- **Q&A:**
    1. *Why must the end of this etch be gentle?* Energetic ions sputter Cu and form CuFx on the pad surface, which hurts UBM adhesion and contact resistance.
    2. *Why can the pad etch be slower near the end?* A low-power, selective final step avoids damaging and fluorinating the exposed Cu pad.

### C190: Strip PR
![cross-section](../figures/C/C190.svg)
- **Mask:** none.
- **What happens:** Resist removed; pad Cu exposed.
- **Why:** Clean surface for polyimide.
- **How (typical):** Mild plasma or solvent strip compatible with exposed Cu [Xiao].
- **Watch out:** Cu oxidation.
- **Q&A:**
    1. *Name one strip method that is safe on the exposed Cu pad and one that is not.* Safe: solvent strip or reducing plasma. Not safe: piranha (dissolves Cu).
    2. *Why is O2 plasma risky on an exposed Cu pad?* It oxidizes the Cu surface, which then needs removal before UBM deposition and may reduce adhesion.

### C191: Polyimide coating
![cross-section](../figures/C/C191.svg)
- **Mask:** none.
- **What happens:** A thick polyimide layer is spin-coated over the passivation.
- **Why:** Mechanical stress buffer between the chip and the bump/underfill/package (thermal-expansion mismatch), protection against scratches and package filler particles, and a shield against alpha particles from lead in the solder and package (soft errors in memory).
- **How (typical):** Photosensitive polyimide (or PBO), about 3 to 10 µm, soft bake [Xiao; Quirk].
- **Watch out:** Thickness uniformity, adhesion, moisture uptake.
- **Note on the slides:** the slides say "polyamide"; the correct material is polyimide (a different polymer).
- **Q&A:**
    1. *Polyimide versus polyamide: what is the difference?* Polyimide contains imide groups (-CO-N-CO-) in a heat-stable ring structure, stable to about 400 °C; polyamides (like nylon) contain amide groups and are far less heat-resistant.
    2. *Why does lead cause soft errors?* Lead contains traces of radioactive isotopes (for example ²¹⁰Po from ²¹⁰Pb) that emit alpha particles; an alpha particle generates charge in silicon that can flip a memory bit. Low-alpha lead and a polyimide shield reduce this.

### C192: Polyimide pad opening
![cross-section](../figures/C/C192.svg)
- **Mask:** Mask 21* (polyimide opening), dark field (if the polyimide is photosensitive and positive-tone; negative-tone polyimides use the inverse).
- **What happens:** The photosensitive polyimide is exposed and developed, opening a window over the pad, then cured; the polyimide covers the passivation edge.
- **Why:** The bump must touch the pad; elsewhere the polyimide stays.
- **How (typical):** Exposure and development like a resist, then cure at about 350 to 400 °C in N2 [Xiao; Quirk].
- **Watch out:** Shrinkage during cure (about 30 to 50 %), sloped sidewalls, residues on the pad.
- **Note on the slides:** the slide says "Strip polyamide"; the step is the polyimide opening (develop) over the pad, not a strip of the whole film.
- **Q&A:**
    1. *Why is a photosensitive polyimide preferred?* It needs no separate resist and etch: the polyimide itself is patterned, saving steps.
    2. *Why does polyimide shrink during cure?* Imidization releases water and solvent and the film densifies; shrinkage of 30 to 50 % must be included in the target thickness.

### C193: Argon sputtering etch
![cross-section](../figures/C/C193.svg)
- **Mask:** none.
- **What happens:** Ar sputter clean of the pad before UBM deposition.
- **Why:** Removes Cu oxide for good UBM adhesion and low resistance.
- **How (typical):** In the UBM deposition system [Xiao].
- **Watch out:** Polyimide damage and outgassing.
- **Q&A:**
    1. *Why is Ar sputtering acceptable here but not in the via pre-clean (C154)?* The pad is surrounded by passivation and polyimide, not by bare low-k; redeposited Cu on these thick protective films does not reach sensitive dielectrics.
    2. *What would happen to UBM adhesion without the sputter clean?* Cu oxide and polymer residue under the UBM would weaken adhesion and raise contact resistance.

### C194: Cr, Cu, Au liner (under-bump metallurgy)
![cross-section](../figures/C/C194.svg)
- **Mask:** none (blanket here; patterned in C197).
- **What happens:** A thin Cr / Cu / Au stack is deposited over the wafer.
- **Why:** Under-bump metallurgy (UBM):
    - Cr: adhesion to the pad and passivation, and diffusion barrier;
    - Cu (often phased Cr-Cu): wettable by solder; forms Cu-Sn intermetallics that hold the bump;
    - Au: thin oxidation protection of the Cu until solder wets it (dissolves into the solder).
- **How (typical):** Evaporation or sputtering, Cr about 0.1 to 0.2 µm, Cu about 1 µm, Au about 0.1 µm (classic IBM C4 UBM) [Xiao; Quirk]. Lead-free bumps typically use Ti/Cu/Ni or similar UBM stacks with plated SnAg.
- **Watch out:** UBM consumption by solder (dewetting), intermetallic growth, adhesion.
- **Today (2020s):** UBM is Ti/Cu seed for electroplated Cu pillars. See [D115](flow-D-gaa-backside.md#d115-ubm-and-seed-sputtering).
- **Q&A:**
    1. *Why can solder not be put directly on the Cu pad or on Al?* Al is not wettable by solder (oxide); bare Cu is consumed quickly by Sn and oxidizes; a UBM gives adhesion, a diffusion barrier, and a controlled wettable surface.
    2. *Why is the Au layer thin?* Thick Au dissolves into the solder and forms brittle Au-Sn intermetallics (gold embrittlement).

### C195: Lead-tin alloy coating
![cross-section](../figures/C/C195.svg)
- **Mask:** none (blanket in this flow; patterned in C196/C197).
- **What happens:** A thick layer of Pb-Sn solder covers the UBM over the whole wafer.
- **Why:** Solder material for the bump.
- **How (typical):** High-lead solder (about 95Pb/5Sn or 97Pb/3Sn, melting about 310 to 320 °C) for C4 on ceramic, or eutectic 63Sn/37Pb (183 °C) for organic substrates; evaporated through a metal mask (original IBM C4 process) or electroplated through a resist mask; tens of µm [Xiao; Quirk]. This flow deposits blanket and patterns by etch.
- **Watch out:** Composition control, thickness uniformity (bump height), alpha emission.
- **Today (2020s):** Pb-Sn is restricted (RoHS): lead-free SnAg caps on Cu pillars, and hybrid Cu-Cu bonding for 3D stacking. See [D117](flow-D-gaa-backside.md#d117-cu-pillar-and-snag-electroplating).
- **Q&A:**
    1. *Why did IBM's C4 use high-lead solder?* High melting point allowed lower-temperature eutectic joints later in assembly without remelting the bumps, and high-Pb solder is ductile (good fatigue resistance) on ceramic substrates.
    2. *What is the main reliability concern of lead in bumps besides toxicity?* Alpha-particle emission from radioactive impurities in Pb, causing soft errors in memory.

### C196: PR coating, A&E, PEB, development
![cross-section](../figures/C/C196.svg)
- **Mask:** Mask 22* (solder bump), clear field (chrome over the bump area, so resist stays there).
- **What happens:** Thick resist coated over the solder and patterned to remain only over the bump area.
- **Why:** Etch mask for solder and UBM.
- **How (typical):** Thick resist (tens of µm), contact/proximity or broadband stepper [Xiao].
- **Watch out:** Resist thickness over the solder topography.
- **Q&A:**
    1. *Why is the bump mask clear field here, unlike the dark-field pad mask?* The resist must remain over the small bump areas and be removed everywhere else; with positive resist the bump areas must be chrome.
    2. *Why is a very thick resist needed for this step?* It must cover the thick solder layer and survive the solder and UBM etches.

### C197: Metal etch (UBM)
![cross-section](../figures/C/C197.svg)
- **Mask:** none (resist from Mask 22*).
- **What happens:** Solder and UBM are etched away outside the bump area; a solder block on UBM remains over the pad.
- **Why:** Isolates the bumps from each other.
- **How (typical):** Wet etches selective for each metal (solder etchant, Cu etch, Cr etch); in plated-bump flows the bump itself masks the UBM etch [Xiao].
- **Watch out:** UBM undercut under the bump edge (weakens adhesion), residues causing shorts between bumps.
- **Q&A:**
    1. *What is UBM undercut and why does it matter?* Lateral wet etching of the UBM under the bump edge; it reduces the bonded area and creates a crack starter for thermal fatigue.
    2. *Why are separate etchants used for solder, Cu, and Cr?* Each metal needs its own chemistry; the selectivity of each step protects the layers that must remain.

### C198: Strip PR
![cross-section](../figures/C/C198.svg)
- **Mask:** none.
- **What happens:** Resist removed; square solder blocks stand on the pads.
- **Why:** Prepare reflow.
- **How (typical):** Solvent strip (plasma would heat and oxidize the solder) [Xiao].
- **Watch out:** Solder oxidation.
- **Q&A:**
    1. *Why avoid O2 plasma strips on solder?* Oxygen and heat oxidize the solder surface, which hinders wetting and reflow.
    2. *Why is the resist removed before reflow?* Resist would burn and contaminate the solder at reflow temperatures and could block surface-tension shaping.

### C199: Lead-tin alloy reflow, solder bump
![cross-section](../figures/C/C199.svg)
- **Mask:** none.
- **What happens:** The wafer is heated above the solder melting point; surface tension pulls each solder block into a ball that wets only the UBM ("controlled collapse": the wettable UBM area fixes the bump base).
- **Why:** Gives round bumps of uniform height for flip-chip joining; the C4 name (Controlled Collapse Chip Connection) comes from the way the solder collapses only within the UBM area when the chip is joined.
- **How (typical):** Reflow in N2 or H2 (or with flux), peak about 30 to 50 °C above the melting point (about 350 to 360 °C for high-Pb, about 220 °C for eutectic); bump height about 75 to 125 µm at 150 to 250 µm pitch in this era [Xiao; Quirk].
- **Watch out:** Voids, bump height variation, intermetallic growth, Au embrittlement if Au is too thick.
- **Q&A:**
    1. *A 100 µm wide, 60 µm tall square block of solder (2D cross-section) reflows into a circular cap on a 100 µm base. Estimate the cap height.* Area 6000 µm²; solve the circular-segment area for chord 100 µm: height about 69 µm (the cap is taller than half the base width).
    2. *What does "controlled collapse" mean?* During joining the molten solder spreads only over the wettable UBM pads on chip and substrate, so surface tension holds the chip at a defined height and self-aligns it.

### C200: Final cross-section with all layers labeled
![cross-section](../figures/C/C200.svg)
- **Mask:** none.
- **What happens:** No processing: the finished structure from the SOI wafer to the solder bump, all layers labelled.
- **Why:** Summary: SOI + STI (isolation), CoSi2 (S/D and gate resistance), W contacts and W local interconnect, five Cu/low-k damascene levels with SiC seals and etch stops, nitride/PSG/nitride passivation, polyimide buffer, UBM, Pb-Sn C4 bump.
- **How (typical):** Flow C uses Masks 0 to 15 named on the slides plus Masks 16* to 22* (via/trench 4 and 5, pad, polyimide, bump): 23 lithography layers in total in this drawing [Xiao].
- **Watch out:** The structure must survive packaging: chip-package interaction (CPI) stress concentrates under bumps and can crack weak low-k layers.
- **Current practice (after Flow C):**
    - **Lead-free bumps.** EU RoHS rules pushed the industry away from lead: the RoHS directive restricts lead to 0.1 % (1000 ppm) in any homogeneous component, and the most prevalent Pb-free bump alloys are SnAg and SnAgCu ([US 8378485](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8378485)). Plated SnAg bumps typically sit on a Ti/Cu/Ni UBM (same source). IBM noted that Pb-containing flip-chip solder bumps were expected to be phased out by 2014 as the RoHS exemption approached ([IBM RC24940](https://dominoweb.draco.res.ibm.com/reports/rc24940.pdf)).
    - **Copper pillars.** Instead of a solder ball, a plated Cu post with a thin solder cap (typically SnAg) joins the chip. Pillars give finer pitch, better electromigration performance, and higher standoff for underfill. Amkor lists pitches down to 30 µm in-line and 30/60 µm staggered ([Amkor](https://amkor.com/technology/copper-pillar/)). An Ansys reliability white paper reports that copper pillar represented about 25 % of the flip-chip market in 2010 and well over 50 % by 2015 ([Ansys](https://www.ansys.com/resource-center/white-paper/the-benefits-and-risks-of-copper-pillar-bumped-flip-chips)).
    - **Micro-bumps and hybrid bonding** continue the trend for 3D stacking (see [today.md](today.md)).
- **Today (2020s):** A 2020s chip has stacked nanosheets, a metal gate, and power delivered from the back of the wafer. See [D119](flow-D-gaa-backside.md#d119-final-cross-section-with-all-layers-labeled).
- **Q&A:**
    1. *List the main changes from Flow B to Flow C and one reason for each.* SOI (lower capacitance, no latch-up); Co salicide (no narrow-line effect); W local interconnect (denser cells); Cu (lower resistivity, better electromigration); low-k (lower capacitance); damascene (Cu cannot be plasma-etched); SiC caps (Cu barrier with lower k than nitride); H2 pre-clean (no Cu resputtering on low-k); polyimide + C4 bumps (flip-chip with area-array I/O).
    2. *Why did flip-chip bumps replace wire bonding for high-performance chips?* Bumps can be placed over the whole die area (area array), giving many more I/Os, shorter connections (lower inductance), and better power delivery than peripheral wire bonds.
    3. *Why did the industry move from Pb-Sn to SnAg bumps and Cu pillars?* Environmental regulation (RoHS) against lead and, for pillars, finer pitch and better electromigration at high current densities.
