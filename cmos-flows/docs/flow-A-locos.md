# Flow A: Early CMOS with LOCOS isolation (1980s)

**Era and scale.** Feature sizes 3 µm down to 0.8 µm, 100 to 150 mm wafers, 7 masks, one aluminium layer. Hong Xiao (2nd ed.) Ch. 14 describes this exact flow; this page follows its step list and redraws every cross-section from the `xsection` model.

**Layout of every figure.** NMOS on the left in the p-type substrate, PMOS on the right inside the N-well, LOCOS field oxide between them and at both edges, and a bond-pad region on field oxide at the far right (on a real die the pads sit at the chip edge; it is drawn here so that the pad opening of A60 is visible). The circuit is a CMOS inverter: the NMOS source goes to VSS, the PMOS source to VDD, and both drains join in one metal line (the output).

**How to read the numbers.** Every number that is not a physical constant is marked *typical* and given as a range. Ranges vary between fabs, generations, and references; where the sources disagree, the step says so. Drawn thicknesses in the figures are schematic (vertical exaggeration ×3, thin films enlarged).

**References used on this page** (cited by short key):

| Key | Reference |
|---|---|
| [Xiao] | H. Xiao, *Introduction to Semiconductor Manufacturing Technology*, 2nd ed., SPIE, 2012. Ch. 14 holds this flow; unit-process chapters cover oxidation, lithography, implantation, etch, CVD, metallization. |
| [Plummer] | J. D. Plummer, M. D. Deal, P. B. Griffin, *Silicon VLSI Technology*, Prentice Hall, 2000. |
| [Campbell] | S. A. Campbell, *Fabrication Engineering at the Micro- and Nanoscale*, 4th ed., Oxford UP, 2013. |
| [Quirk] | M. Quirk, J. Serda, *Semiconductor Manufacturing Technology*, Prentice Hall, 2001. |
| [Wolf] | S. Wolf, R. N. Tauber, *Silicon Processing for the VLSI Era*, Vols. 1 to 3, Lattice Press. |
| [Sze] | S. M. Sze, M. K. Lee, *Semiconductor Devices: Physics and Technology*, 3rd ed., Wiley, 2012. |

Unit-process background is in [docs/modules](modules/index.md). Masks are listed in [masks.md](masks.md).

---

## Part 1: LOCOS isolation (A1 to A12)

### A1: Wafer clean
![cross-section](../figures/A/A1.svg)
- **Mask:** none.
- **What happens:** The bare p-type (100) wafer is cleaned in wet chemistry. Nothing is added or removed in the drawing; only particles, organics, metal ions, and native oxide are removed from the surface.
- **Why:** The pad oxide grown next is the first film on the silicon. Particles cause pinholes and local defects; metal ions (Na, K, Fe, Cu) end up in the oxide and shift threshold voltages or reduce minority-carrier lifetime. Skipping the clean gives non-uniform oxide and yield loss that cannot be fixed later.
- **How (typical):** RCA sequence [Xiao; Plummer; Campbell]:
    - SC-1 (NH4OH : H2O2 : H2O ≈ 1:1:5 to 1:2:7, 70 to 80 °C, about 10 min) removes organics and particles by slight oxidation and etching of the surface;
    - SC-2 (HCl : H2O2 : H2O ≈ 1:1:6 to 1:2:8, 70 to 80 °C, about 10 min) removes metal ions;
    - dilute HF (about 1:50 to 1:100, tens of seconds) removes the chemical oxide;
    - DI-water rinse and spin dry. Often a piranha step (H2SO4 : H2O2, 120 to 150 °C) comes first for heavy organics.
- **Watch out:** SC-1 roughens silicon if too hot or too concentrated (micro-roughness lowers gate-oxide quality later); re-deposition of metals from contaminated baths; watermarks if the wafer dries unevenly after HF (the surface is hydrophobic).
- **Q&A:**
    1. *Why does SC-2 follow SC-1, and not the reverse?* SC-1 is alkaline and can leave metal hydroxides on the surface (Fe, Zn, Al); SC-2 is acidic and dissolves them as soluble chlorides. Done in reverse order, the last bath would leave the metal contamination behind.
    2. *After the HF dip, is the wafer surface hydrophilic or hydrophobic, and why does it matter?* Hydrophobic, because HF leaves a hydrogen-terminated Si surface. Water beads up, so drying must be fast and even (spin or Marangoni dryer) to avoid watermarks.
    3. *Why is a clean always placed directly before a thermal step?* Furnace steps at 900 to 1100 °C drive any contamination into the silicon or oxide, where it can no longer be removed.

### A2: Pad oxidation
![cross-section](../figures/A/A2.svg)
- **Mask:** none.
- **What happens:** A thin thermal SiO2 layer grows on the whole wafer. Oxygen diffuses through the growing oxide and reacts at the Si/SiO2 interface, so silicon is consumed: about 0.44 nm of Si for every 1 nm of oxide [Xiao; Plummer]. The interface moves slightly down into the wafer.
- **Why:** Silicon nitride has a large tensile stress (around 1 GPa for LPCVD nitride) and a poor thermal-expansion match to silicon. Placed directly on silicon it creates dislocations during the long LOCOS oxidation. The pad oxide is a cushion that relaxes this stress. Without it: crystal defects and junction leakage. If too thick: oxidant diffuses farther under the nitride, giving a longer bird's beak (A11).
- **How (typical):** Dry O2 (sometimes with HCl or TCA for Na gettering), 900 to 1000 °C, horizontal or vertical furnace, thickness 15 to 50 nm [Xiao; Wolf Vol. 2]. The thinner end applies to later, smaller generations.
- **Watch out:** Thickness non-uniformity (it sets the bird's-beak length); organic or metal contamination from A1 trapped in the oxide.
- **Q&A:**
    1. *A 40 nm pad oxide is grown. How much silicon is consumed?* About 0.44 × 40 nm = 17.6 nm.
    2. *Why use dry O2 here and not steam?* Dry oxidation is slow, so a thin layer can be controlled precisely, and dry oxide is denser with fewer defects. Steam would overshoot a 30 nm target within seconds to minutes at 1000 °C.
    3. *What happens to the bird's beak if the pad oxide is made thicker?* It gets longer, because the pad oxide is a lateral path for oxidant under the nitride edge. Thin pad oxide gives a shorter beak but more stress; the thickness is a trade-off.

### A3: LPCVD silicon nitride
![cross-section](../figures/A/A3.svg)
- **Mask:** none.
- **What happens:** A conformal Si3N4 film deposits on the pad oxide from the gas phase. Reaction (typical): 3 SiH2Cl2 + 4 NH3 → Si3N4 + 6 HCl + 6 H2.
- **Why:** Nitride is the oxidation mask of LOCOS. Oxygen and water diffuse very slowly through Si3N4, so the silicon under the nitride (the future active areas) does not oxidize in A11. Too thin: oxidant leaks through and the nitride itself oxidizes; too thick: more stress and more defects at the active edges.
- **How (typical):** LPCVD hot-wall tube, dichlorosilane + ammonia, 700 to 800 °C, 0.1 to 1 Torr, 100 to 200 nm [Xiao; Plummer]. LPCVD gives excellent uniformity and conformality on many wafers at once.
- **Watch out:** Film stress (cracking, wafer bow), particles from the tube walls, nitride also deposits on the wafer backside (usually harmless here).
- **Q&A:**
    1. *Why LPCVD and not PECVD for this nitride?* LPCVD nitride is stoichiometric with little hydrogen and is dense, so it is a better oxidation mask. PECVD nitride (300 to 400 °C) contains 15 to 30 % hydrogen and is used later only where low temperature is required (passivation, A59).
    2. *Why is the deposition rate of LPCVD almost independent of wafer position in the tube?* At low pressure the reaction is surface-reaction-limited, not mass-transport-limited, so the rate depends mainly on temperature, which is uniform in a hot-wall tube.

### A4: Photoresist coating
![cross-section](../figures/A/A4.svg)
- **Mask:** none.
- **What happens:** Liquid positive photoresist is spin-coated on the nitride and soft-baked. The resist is a novolac resin with a diazonaphthoquinone (DNQ) inhibitor in solvent.
- **Why:** The resist will carry the active-area pattern of Mask 1. Thickness must be uniform so that the exposure dose is correct everywhere.
- **How (typical):** Vapour prime with HMDS (adhesion promoter); spin at 3000 to 6000 rpm to 1.0 to 1.5 µm (g-line/i-line resists of the 1980s); soft bake 90 to 110 °C on a hot plate for 30 to 90 s to drive out solvent [Xiao; Quirk]. Edge-bead removal at the wafer rim.
- **Watch out:** Comets and striations from particles, edge bead, poor adhesion without HMDS (resist lifts during wet steps), too little soft bake (resist sticks to the mask in contact printing).
- **Q&A:**
    1. *How does resist thickness scale with spin speed?* Roughly t ∝ 1/√ω. Doubling the speed from 2000 to 4000 rpm thins the film by about √2.
    2. *Why is HMDS needed on an oxide or nitride surface?* These surfaces carry OH groups and adsorbed water, so they are hydrophilic. HMDS replaces OH with methyl groups and makes the surface hydrophobic, which improves wetting and adhesion of the organic resist.

### A5: Mask 1 (LOCOS/active) alignment
![cross-section](../figures/A/A5.svg)
- **Mask:** Mask 1, active area (also called LOCOS, OD, or diffusion mask). Clear field: chrome covers the active areas, the field region is clear. Assumes positive resist.
- **What happens:** The reticle (or full-wafer mask) is positioned over the wafer. No layer changes. For the first mask there is nothing to align to on the wafer except the flat or notch, so this step defines the reference marks that all later masks align to.
- **Why:** Mask 1 sets where transistors can be built. All 6 later masks are aligned to the marks printed with it.
- **How (typical):** 1980s tools: contact and proximity printers early, then 1:1 projection aligners (Perkin-Elmer Micralign), then g-line (436 nm) and i-line (365 nm) 5:1 or 10:1 steppers by the late 1980s [Xiao; Quirk]. Overlay tolerance typically about 1/3 to 1/4 of the minimum feature.
- **Watch out:** Rotation and run-out errors, mask defects (chrome spots print as nitride islands), mask contamination in contact printing.
- **Q&A:**
    1. *Why is this mask called "clear field"?* Most of the mask area (the field between features) is transparent; the features (active areas) are chrome. With positive resist, the resist under the chrome stays, protecting the nitride over the active areas.
    2. *What would happen with negative resist and the same mask?* The image would be inverted: resist would remain over the field and the nitride would be removed from the active areas. A mask for negative resist must have the opposite polarity.

### A6: Exposure
![cross-section](../figures/A/A6.svg)
- **Mask:** Mask 1 (clear field).
- **What happens:** UV light passes through the clear areas of the mask. In the exposed positive resist, the DNQ inhibitor converts to an indene carboxylic acid that dissolves in basic developer. The unexposed resist over the active areas is unchanged. The drawing shows exposed resist with a dotted fill.
- **Why:** Transfers the active-area pattern into a latent image in the resist.
- **How (typical):** Mercury lamp g-line (436 nm) or i-line (365 nm), dose about 50 to 200 mJ/cm² depending on resist and thickness [Xiao; Quirk]. Resolution of projection optics R = k1·λ/NA; in the 1980s NA 0.28 to 0.45.
- **Watch out:** Standing waves in the resist from reflection off the nitride (rippled sidewalls; reduced by a post-exposure bake), over/under exposure changes linewidth, focus errors on non-flat wafers.
- **Q&A:**
    1. *Calculate the resolution of an i-line stepper with NA = 0.45 and k1 = 0.8.* R = 0.8 × 365 nm / 0.45 ≈ 0.65 µm, enough for the 0.8 µm end of this flow.
    2. *Why is depth of focus a problem for later masks in this flow but less for Mask 1?* Mask 1 is printed on a flat wafer. After LOCOS and poly the surface has steps of several hundred nm, and DOF = k2·λ/NA² is only about 1 to 2 µm, so later layers can be partly out of focus.

### A7: Development
![cross-section](../figures/A/A7.svg)
- **Mask:** none (pattern from Mask 1).
- **What happens:** The developer dissolves the exposed resist. Resist remains only over the active areas; the nitride over the field region is now uncovered.
- **Why:** Creates the physical resist mask for the nitride etch.
- **How (typical):** Aqueous alkaline developer: TMAH about 2.38 % (metal-ion-free), or in early fabs NaOH/KOH-based developers; puddle or spray, 30 to 60 s; rinse; hard bake 110 to 130 °C to toughen the resist for etching [Xiao; Quirk]. After development, inspection (ADI) of linewidth and overlay; failing wafers are reworked by stripping and re-coating.
- **Watch out:** Scumming (thin resist left in open areas), resist lifting, linewidth changes from developer temperature or time.
- **Q&A:**
    1. *Why is development followed by inspection, and why is that important now?* Before etching, a bad pattern can be stripped and redone (rework). After the etch, the pattern is permanent in the nitride.
    2. *Why did fabs move from NaOH/KOH developers to TMAH?* Sodium and potassium are mobile ions in SiO2 and shift MOS threshold voltages. TMAH contains no metal ions.

### A8: Etch nitride
![cross-section](../figures/A/A8.svg)
- **Mask:** none (resist from Mask 1 is the etch mask).
- **What happens:** Plasma etch removes the nitride where the resist is open. The etch stops on (and slightly into) the pad oxide. Nitride remains as islands over the active areas.
- **Why:** The patterned nitride is the hard mask for LOCOS oxidation. Under-etch leaves nitride residue in the field (no field oxide grows there); over-etch thins the pad oxide and may reach the silicon.
- **How (typical):** RIE or plasma etch with fluorine chemistry, for example CF4/O2, SF6, or CHF3/O2, at tens to a few hundred mTorr; anisotropic profile; selectivity nitride:oxide about 3 to 10 [Xiao; Plummer]. Early fabs also used hot H3PO4 with an oxide hard mask.
- **Watch out:** Undercut and linewidth loss if the etch is too isotropic, resist erosion, pad-oxide punch-through.
- **Q&A:**
    1. *Why does the etch stop on the pad oxide and not on silicon?* The pad oxide must stay to protect the silicon surface and to cushion the nitride edge during LOCOS; the selectivity of the fluorine chemistry for nitride over oxide gives a usable stop.
    2. *If the nitride is 150 nm and the etch rate is 100 nm/min with 20 % over-etch, how long is the etch?* 150/100 = 1.5 min plus 20 % = 1.8 min.

### A9: Strip photoresist
![cross-section](../figures/A/A9.svg)
- **Mask:** none.
- **What happens:** All resist is removed. Nitride islands on pad oxide remain.
- **Why:** In this flow the channel-stop implant (A10) uses the nitride as its mask, and the resist must be gone before the high-temperature LOCOS oxidation anyway (resist burns and contaminates furnaces).
- **How (typical):** O2 plasma ashing (barrel or downstream asher), then a piranha (H2SO4 : H2O2) clean; safe here because there is no metal on the wafer [Xiao; Quirk].
- **Watch out:** Residues (especially resist hardened by etch plasma), plasma charging of the thin oxide.
- **Q&A:**
    1. *Many fabs implant the channel stop with the resist still on. What is the trade-off?* Resist plus nitride gives a thicker mask, so a higher implant energy can be used. Stripping first, as here, relies on nitride + pad oxide alone, which limits the energy, but avoids implanting into resist and the harder-to-strip, implant-hardened crust.
    2. *Why is piranha forbidden later in the flow but allowed here?* Piranha attacks aluminium. Here there is no metal yet.

### A10: Isolation (p+ channel-stop) implantation
![cross-section](../figures/A/A10.svg)
- **Mask:** none (nitride is the implant mask; self-aligned to Mask 1).
- **What happens:** Boron ions are implanted over the whole wafer. Over the active areas the nitride + pad oxide stop them; in the field they pass through the thin pad oxide into the silicon and form a shallow p+ (more exactly p-type, higher than substrate) layer.
- **Why:** A metal or poly line crossing the field oxide forms a parasitic MOS transistor (the field oxide is its gate oxide). Raising the doping under the field oxide raises the threshold voltage of this parasitic transistor so it never turns on, preventing leakage between neighbouring n+ regions. Without it: field inversion, leakage between NMOS devices.
- **How (typical):** B+ (sometimes BF2+), dose about 1×10¹³ to 1×10¹⁴ cm⁻², energy about 25 to 100 keV, limited so that the nitride/oxide stack blocks the ions [Xiao; Wolf Vol. 2; Plummer].
- **Watch out:** Boron is partly consumed and segregates into the growing oxide during LOCOS (A11), so the dose must be chosen with that loss in mind; lateral diffusion of the channel stop into the active area raises VT at the device edge (narrow-width effect) and increases junction capacitance.
- **Q&A:**
    1. *Why is the channel stop more critical for NMOS than for PMOS in this flow?* Positive oxide charge and boron depletion into the oxide both make the p-type field surface easier to invert. The N-well field surface tends to accumulate instead, and the N-well dose is already higher than the substrate.
    2. *Field oxide 0.6 µm, substrate 10¹⁵ cm⁻³. Why is that not enough without a channel stop?* The parasitic field transistor VT may be only a few volts at that doping; with 5 V lines crossing it, it can turn on. Raising the surface doping to about 10¹⁶ to 10¹⁷ cm⁻³ raises the field VT to well above the supply.
    3. *What is the "narrow-width effect"?* Channel-stop boron diffuses laterally under the bird's beak into the edge of the channel, so a narrow transistor has a larger fraction of its width at high doping and therefore a higher VT.

### A11: LOCOS oxidation
![cross-section](../figures/A/A11.svg)
- **Mask:** none (nitride from Mask 1 is the oxidation mask).
- **What happens:** Wet oxidation grows thick field oxide where there is no nitride. Silicon is consumed (0.44 × oxide thickness) so about 44 % of the oxide lies below the original surface and 56 % above it: the field oxide is semi-recessed. Oxidant diffuses laterally through the pad oxide under the nitride edge and grows a wedge of oxide there (the bird's beak), which lifts the nitride edge. The channel-stop boron is pushed down and partly taken into the oxide.
- **Why:** The thick field oxide isolates neighbouring transistors and keeps the field parasitic transistor off (together with the channel stop). It also reduces the capacitance of interconnect lines running above it.
- **How (typical):** Wet O2 (H2/O2 pyrogenic steam) at 950 to 1100 °C, several hours, field oxide 0.4 to 1.0 µm [Xiao; Plummer; Wolf Vol. 2]. Bird's-beak length is of the order of the oxide thickness (often quoted 0.5 to 1 × t_ox), which is why LOCOS stops scaling below about 0.5 µm pitch.
- **Watch out:**
    - Bird's beak: encroaches into the active area and reduces the effective transistor width.
    - White ribbon (Kooi effect): NH3 from the nitride/steam reaction forms a thin nitride layer at the silicon surface at the active edge; it later blocks gate oxidation locally and causes weak spots in the gate oxide (fixed by the sacrificial oxide, A22/A23).
    - Stress-induced dislocations at the nitride edge, field-oxide thinning in narrow openings.
- **Q&A:**
    1. *A 0.6 µm field oxide is grown. How far is the Si/SiO2 interface pushed below the original surface, and how high does the oxide top stand above it?* Si consumed = 0.44 × 0.6 = 0.264 µm below; 0.56 × 0.6 = 0.336 µm above.
    2. *Why is steam used instead of dry O2?* The parabolic rate constant B for steam is roughly 10 to 20 × higher than for dry O2 at the same temperature, so a thick oxide grows in hours instead of days [Plummer, Deal-Grove tables].
    3. *Name two ways to reduce the bird's beak.* Thinner pad oxide with thicker nitride (poly-buffered LOCOS), recessed or sealed-interface LOCOS (SILO), or, finally, replacing LOCOS by shallow trench isolation (Flow B).
    4. *Why does the nitride edge bend upwards in the figure?* The oxide wedge growing underneath has a larger volume than the silicon it replaces and pushes the flexible nitride edge up.

### A12: Strip nitride and pad oxide, clean
![cross-section](../figures/A/A12.svg)
- **Mask:** none.
- **What happens:** Hot phosphoric acid removes all nitride. A short HF etch removes the pad oxide from the active areas; the thick field oxide loses a similar thickness from its top but remains. The active silicon is now bare between the LOCOS regions.
- **Why:** The nitride and pad oxide were only needed for LOCOS; transistors need fresh, clean silicon.
- **How (typical):** H3PO4 at about 150 to 180 °C (160 °C common), selectivity nitride:oxide about 10 to 40; then dilute or buffered HF, timed to the pad-oxide thickness plus about 10 to 20 % over-etch; RCA clean [Xiao; Plummer]. Before H3PO4 a short HF dip removes the thin oxynitride that forms on the nitride surface during LOCOS, otherwise the nitride strip stalls.
- **Watch out:** Nitride residues (white ribbon remains, see A11), field-oxide thinning from repeated HF steps, HF undercut at the bird's-beak tip.
- **Q&A:**
    1. *Why a short HF dip before the phosphoric acid?* During steam oxidation the nitride surface converts to an oxynitride/oxide layer of a few nm, which hot H3PO4 etches very slowly.
    2. *Each HF step thins the field oxide. Add up the losses in this flow.* Pad oxide strip (A12), screen oxide strip (A21), sacrificial oxide strip (A23) each remove some tens of nm; together 50 to 150 nm of field oxide can be lost, which must be included in the field-oxide target thickness.

---

## Part 2: N-well (A13 to A20)

### A13: Screen oxidation
![cross-section](../figures/A/A13.svg)
- **Mask:** none.
- **What happens:** A thin thermal oxide grows on the active silicon. The field oxide also thickens very slightly (growth slows strongly on thick oxide, as the Deal-Grove model predicts).
- **Why:** The screen oxide protects the silicon during implantation: it catches contamination sputtered from the implanter (metals, carbon), protects the surface from resist residues, and scatters the incoming ions so fewer travel down crystal channels (reduces channeling).
- **How (typical):** Dry O2, 900 to 1000 °C, 10 to 40 nm [Xiao; Plummer].
- **Watch out:** Non-uniform thickness shifts the implanted profile; too thick a screen absorbs part of the dose.
- **Q&A:**
    1. *What is ion channeling, and how does a screen oxide reduce it?* Ions entering along a low-index crystal direction travel deep through open channels between atomic rows, giving a deep tail in the dopant profile. An amorphous oxide layer randomizes the ion directions before they reach the crystal. The usual 7° wafer tilt does the same.
    2. *Why does the field oxide barely grow during this step?* Oxidant must diffuse through the existing 0.5 µm oxide; in the parabolic regime the extra growth for a thin-oxide time budget is only a few nm.

### A14: Photoresist coating
![cross-section](../figures/A/A14.svg)
- **Mask:** none.
- **What happens:** Resist is spun on and soft-baked. Unlike A4, the surface now has the LOCOS topography; the resist partly planarizes it, so it is thinner over the field oxide and thicker over the active areas.
- **Why:** The resist must block the N-well implant from the NMOS area. It must be thick enough everywhere (including over high points) to stop the phosphorus ions.
- **How (typical):** As in A4, but thickness chosen from the implant energy: 1.0 to 2.0 µm for phosphorus up to about 150 to 200 keV [Xiao].
- **Watch out:** Thinner resist on high points can let ions through; reflective notching at the LOCOS slopes.
- **Q&A:**
    1. *Why must implant-mask resist be thicker than etch-mask resist?* Its job is to stop ions: the resist thickness must exceed the projected range plus several standard deviations (Rp + 4 to 6 ΔRp) of the ions in resist.
    2. *Phosphorus at 150 keV has Rp ≈ 0.4 µm and ΔRp ≈ 0.1 µm in resist (approximate). Is 1.2 µm enough?* Rp + 6 ΔRp ≈ 1.0 µm < 1.2 µm, so yes.

### A15: Mask 2 (N-well) alignment
![cross-section](../figures/A/A15.svg)
- **Mask:** Mask 2, N-well. Dark field: chrome everywhere except the N-well window (assuming positive resist).
- **What happens:** The mask is aligned to the Mask 1 marks. No layer change.
- **Why:** Defines the area that becomes N-type for the PMOS. The well edge is placed under the field oxide between NMOS and PMOS, so overlay errors do not shift it into an active area.
- **How (typical):** As A5; overlay to Mask 1 within about ±0.3 to ±1 µm for this era [Xiao; Quirk]. The well is a large, non-critical feature.
- **Watch out:** Misalignment that moves the well edge close to an n+ or p+ region increases latch-up risk and leakage.
- **Q&A:**
    1. *Why is the N-well mask a non-critical layer even though it is important?* Its features are large and the design rules include generous spacing of the well edge to the active areas, so a few hundred nm of overlay error is harmless.
    2. *Why is the well formed after LOCOS in this flow, and what is the alternative?* Doing it after LOCOS avoids the long LOCOS oxidation diffusing the well further. Many flows do the opposite (well first, then LOCOS), using the LOCOS thermal cycle as part of the drive-in, as Flow B does with its wells first.

### A16: Exposure
![cross-section](../figures/A/A16.svg)
- **Mask:** Mask 2 (dark field).
- **What happens:** UV light exposes the resist only in the N-well window.
- **Why:** Latent image of the N-well region.
- **How (typical):** g-line/i-line, dose adjusted for the thicker resist (often 1.3 to 2 × that of a thin resist) [Xiao].
- **Watch out:** Swing curve: dose to clear changes periodically with resist thickness, and the thickness varies over the LOCOS topography.
- **Q&A:**
    1. *What is a swing curve?* The plot of required exposure dose (or linewidth) versus resist thickness, which oscillates with period λ/(2n) because of thin-film interference between the incident and reflected light.
    2. *Why does the N-well mask need a higher dose than the Mask 1 exposure?* The implant resist is thicker (1 to 2 µm), so more energy is needed to expose it through its full depth; the dose-to-clear scales roughly with thickness.

### A17: Development
![cross-section](../figures/A/A17.svg)
- **Mask:** none (pattern from Mask 2).
- **What happens:** The exposed resist dissolves; the N-well region (PMOS active area and the edges of the surrounding field oxide) is uncovered.
- **Why:** Resist now masks the NMOS side and the pad region from the phosphorus implant.
- **How (typical):** TMAH 2.38 %, then hard bake 110 to 130 °C (a stiff resist resists implant heating better) [Xiao].
- **Watch out:** Resist residues in the window would block part of the implant dose.
- **Q&A:**
    1. *Why is the hard bake especially important before a high-dose implant?* Ion beams heat the resist; under-baked resist outgasses, reticulates, or flows, which distorts the mask edge and contaminates the implanter vacuum.
    2. *What would happen if the development time were too short?* A thin resist film (scum) would stay in the N-well window and absorb part of the phosphorus dose, giving a lighter, shallower well and a shifted PMOS threshold.

### A18: N-well implantation (phosphorus)
![cross-section](../figures/A/A18.svg)
- **Mask:** none (resist from Mask 2).
- **What happens:** Phosphorus ions enter the silicon through the screen oxide in the window. The resist stops them over the NMOS side; the thick field oxide stops most of them under the LOCOS. A shallow n-type layer (as-implanted) forms in the PMOS active area.
- **Why:** The N-well is the body of the PMOS transistors. Its doping sets the PMOS threshold voltage (together with a VT adjust in later flows), the punch-through margin, and the well-to-substrate isolation.
- **How (typical):** P+, dose about 1×10¹² to 1×10¹³ cm⁻², energy about 50 to 200 keV, 7° tilt [Xiao; Plummer; Wolf Vol. 2].
- **Watch out:** Channeling (tilt and screen oxide), resist outgassing, dose errors from beam-current measurement (secondary electrons, wafer charging).
- **Q&A:**
    1. *Calculate the implant time for a 3×10¹² cm⁻² dose on a 150 mm wafer with 10 µA beam current.* Q = dose × q × area = 3×10¹² × 1.6×10⁻¹⁹ × 177 cm² ≈ 8.5×10⁻⁵ C; t = Q/I ≈ 8.5 s (plus scanning overhead).
    2. *Peak concentration for 3×10¹² cm⁻² with ΔRp = 0.05 µm?* Np = Q/(√(2π)·ΔRp) = 3×10¹²/(2.507 × 5×10⁻⁶ cm) ≈ 2.4×10¹⁷ cm⁻³.
    3. *Why phosphorus and not arsenic for the well?* Phosphorus is lighter, so it goes deeper at the same energy, and it diffuses faster, which helps the drive-in form a deep well in a reasonable time.

### A19: Strip photoresist
![cross-section](../figures/A/A19.svg)
- **Mask:** none.
- **What happens:** All resist is removed; the as-implanted well is shallow.
- **Why:** The resist cannot enter the drive-in furnace.
- **How (typical):** O2 plasma ash then piranha/RCA clean [Xiao].
- **Watch out:** The implanted resist surface forms a hard carbonized crust that can "pop" when heated quickly in the asher (solvent trapped below); use a gentle ramp or a two-step ash.
- **Note on the slides:** the lecture slide titles this step "Trip Photoresist" (typo for Strip) and numbers two steps "13".
- **Q&A:**
    1. *What is resist popping, and how is it avoided?* After high-dose implantation the top of the resist cross-links into a crust. Heating it quickly in an asher makes the softer resist underneath outgas and burst the crust, scattering residue. Lower temperature first, or a wet strip, avoids it.
    2. *Why is the resist stripped before the drive-in rather than after?* Resist decomposes and burns at furnace temperatures, contaminating the tube and the wafer with carbon and metals; no organic material may enter a furnace.

### A20: N-well drive-in
![cross-section](../figures/A/A20.svg)
- **Mask:** none.
- **What happens:** A long high-temperature anneal diffuses the phosphorus deep into the silicon. The well grows vertically and laterally (lateral spread is roughly 0.7 to 0.8 × the vertical depth), so its edge moves under the field oxide. The channel-stop boron also diffuses a little.
- **Why:** The well must be deep (several µm) so that the p+ source/drain-to-substrate punch-through and the vertical parasitic PNP of latch-up are controlled.
- **How (typical):** 1000 to 1200 °C, several hours (2 to 10 h), N2 with a little O2, final well depth 2 to 5 µm [Xiao; Wolf Vol. 2; Plummer].
- **Watch out:** Lateral diffusion widens the well and costs area; dose loss by out-diffusion if the surface is not capped; long thermal budget also diffuses every other dopant present.
- **Q&A:**
    1. *The diffusivity of P at 1150 °C is about 1×10⁻¹² cm²/s. Estimate the diffusion length √(Dt) after 5 h.* √(1×10⁻¹² × 18000) ≈ 1.3×10⁻⁴ cm = 1.3 µm; the junction depth with a deep Gaussian is about 2√(Dt)·√(ln(Np/NB)), i.e. a few µm.
    2. *In the figure, the channel stop under the middle field oxide sits inside the N-well. Is that a problem?* The N-well dose is higher than the channel-stop dose there, so the net doping stays n-type and the drawing shows the well on top. In real layouts, some flows block the channel stop from the well or use a separate n-type field implant.
    3. *Why are twin-well processes (Flow B) preferred later?* A single N-well in a lightly doped p-substrate leaves NMOS doping set by the substrate. Separate N- and P-wells let both transistors be optimized independently.

---

## Part 3: Gate (A21 to A31)

### A21: Strip screen oxide
![cross-section](../figures/A/A21.svg)
- **Mask:** none.
- **What happens:** HF removes the screen oxide (which now contains implant damage and contamination). The field oxide is thinned by the same amount.
- **Why:** The gate oxide must grow on fresh silicon, never on an implanted, contaminated oxide.
- **How (typical):** Dilute HF (1:50 to 1:100) or buffered HF, timed with 10 to 30 % over-etch [Xiao].
- **Watch out:** Field-oxide loss; HF etches slightly into the bird's-beak tip and exposes the active edge.
- **Q&A:**
    1. *Why not simply leave the screen oxide and grow the gate oxide on top of it?* Implanted oxide contains broken bonds, trapped charge, and metal contamination from the implanter. Gate oxide quality (breakdown field, interface trap density) would be poor.
    2. *The field oxide is 600 nm and each HF strip removes 30 nm from it. How much field oxide is lost in A12, A21, and A23 together?* About 90 nm, so roughly 15 % of the field oxide; the target LOCOS thickness must include this loss.

### A22: Grow sacrificial oxide
![cross-section](../figures/A/A22.svg)
- **Mask:** none.
- **What happens:** A thin oxide is grown on the active areas; it consumes the top layer of silicon including the white-ribbon nitride at the active edges (Kooi effect) and surface damage.
- **Why:** Removes the Kooi nitride and the damaged surface left by LOCOS and the implants, so that the gate oxide grows uniformly. Without it: thin gate oxide at the active edges, early breakdown (low Qbd), high leakage.
- **How (typical):** Dry or wet O2, 900 to 1000 °C, 20 to 50 nm [Xiao; Wolf Vol. 2].
- **Watch out:** Too thin a sacrificial oxide leaves the white ribbon partly in place.
- **Q&A:**
    1. *Explain the Kooi effect in two sentences.* During wet LOCOS oxidation, H2O reacts with the nitride to release NH3, which diffuses through the oxide to the Si surface at the active edge and nitrides it. This thin nitride layer blocks the later gate oxidation locally ("white ribbon"), giving thin oxide there.
    2. *Why is it called "sacrificial"?* It is grown only to be removed: oxidation consumes and the HF strip then removes the defective silicon surface.

### A23: Strip sacrificial oxide
![cross-section](../figures/A/A23.svg)
- **Mask:** none.
- **What happens:** HF removes the sacrificial oxide; fresh silicon is exposed. The field oxide is thinned again.
- **Why:** Leaves a clean, defect-free surface immediately before gate oxidation.
- **How (typical):** Dilute HF, timed with over-etch; followed by RCA clean and gate oxidation with minimal queue time (often less than a few hours) [Xiao; Plummer].
- **Watch out:** Queue time: native oxide and airborne contamination regrow on the bare silicon; field-oxide recession at the active edge causes a "corner" where the gate oxide later thins (edge leakage).
- **Q&A:**
    1. *Why is there a strict maximum queue time between this step and gate oxidation?* A hydrophobic bare surface picks up native oxide, organics, and particles from the cleanroom air within hours, which degrades gate-oxide integrity.
    2. *Why is the sacrificial oxide removed in HF and not left as gate oxide?* It contains the defects it was grown to consume (Kooi nitride, implant damage, contamination); a fresh oxide grown on the clean surface has far better breakdown and interface quality.

### A24: Grow gate oxide
![cross-section](../figures/A/A24.svg)
- **Mask:** none.
- **What happens:** The thin, high-quality gate oxide grows on the active silicon. Field oxide thickens marginally.
- **Why:** The gate oxide is the dielectric of the MOS capacitor; its thickness sets the gate capacitance Cox = εox/tox, therefore the drive current and threshold voltage. It is the most critical film in the flow.
- **How (typical):** Dry O2, often with HCl or TCA (1 to 3 %) for mobile-ion gettering, 900 to 1000 °C; thickness about 15 to 70 nm across this era (thicker at 3 µm, about 15 to 25 nm at 0.8 µm) [Xiao; Wolf Vol. 1; Sze]. Post-oxidation anneal in N2 or Ar reduces fixed charge.
- **Watch out:** Pinholes from particles, mobile ions (Na⁺), interface traps, thinning at the active edges (white ribbon, corner), thickness non-uniformity.
- **Q&A:**
    1. *Calculate Cox for tox = 20 nm.* Cox = 3.9 × 8.85×10⁻¹⁴ F/cm / 2×10⁻⁶ cm ≈ 1.73×10⁻⁷ F/cm² (173 nF/cm²).
    2. *Why is HCl added during gate oxidation?* Chlorine binds mobile Na⁺ and metal ions at the interface, getters them, and improves breakdown strength.
    3. *Why dry oxygen for the gate oxide?* Slower growth gives precise thickness control, and dry oxide has lower interface-trap and fixed-charge densities than steam oxide.

### A25: Deposit polysilicon
![cross-section](../figures/A/A25.svg)
- **Mask:** none.
- **What happens:** A conformal polysilicon film deposits by LPCVD over the gate oxide and field oxide. The poly is then doped n+ (in this era usually by POCl3 diffusion or by implant) to make it conductive.
- **Why:** Poly is the gate electrode and a short-range interconnect. Unlike Al, it survives the later high-temperature steps, which allows self-aligned source/drain implants (A36, A41).
- **How (typical):** SiH4 → Si + 2 H2, 580 to 650 °C, 0.2 to 1 Torr, 300 to 500 nm [Xiao; Plummer]. Below about 580 °C the film is amorphous (used in Flow C).
- **Watch out:** Grain-size control (affects etch roughness and sheet resistance), boron penetration if p+ poly is used later, POCl3 doping can attack the gate oxide edge.
- **Q&A:**
    1. *Why did poly replace Al as gate material in the 1970s?* Al melts at 660 °C, so source/drain had to be formed before the gate, and the gate had to overlap them (large overlap capacitance). Poly withstands 1000 °C, so the gate can be patterned first and used as the implant mask: self-aligned gates.
    2. *Sheet resistance of 400 nm n+ poly with ρ = 1 mΩ·cm?* Rs = ρ/t = 1×10⁻³ / 4×10⁻⁵ = 25 Ω/sq.

### A26: Photoresist coating
![cross-section](../figures/A/A26.svg)
- **Mask:** none.
- **What happens:** Resist is spun on the poly and soft-baked.
- **Why:** For the gate mask, the most critical lithography layer, because the gate length sets transistor speed and threshold.
- **How (typical):** Thinner resist than for implants, about 0.8 to 1.2 µm, for better resolution and depth of focus; sometimes with a bottom anti-reflective coating on the reflective poly [Xiao; Quirk].
- **Watch out:** Reflective notching: light reflected from the sloped poly over the LOCOS edge exposes resist sideways and notches the gate line.
- **Q&A:**
    1. *Why is resist thickness more critical on the gate layer than on the well layer?* Gate linewidth must be controlled to about ±10 % of L; resist thickness changes the effective dose through the swing curve and changes linewidth. The well layer tolerates large linewidth errors.
    2. *What is the resist doing at the edges of the LOCOS steps here?* It partly planarizes the topography: thinner over high points, thicker in low areas, which changes exposure locally (swing curve) and gate linewidth near steps.

### A27: Mask 3 (gate & local interconnect) alignment
![cross-section](../figures/A/A27.svg)
- **Mask:** Mask 3, gate and local interconnect (poly). Clear field: chrome lines define the gates and poly lines.
- **What happens:** The mask is aligned to the Mask 1 (active) marks. No layer change.
- **Why:** The gates must cross the active areas with enough overlap onto the field oxide (end-cap) so that there is no short channel path at the gate ends.
- **How (typical):** Stepper, alignment to Mask 1, overlay ±0.2 to ±0.5 µm for this era [Xiao].
- **Watch out:** Gate end-cap too short due to misalignment and line-end shortening: source and drain short around the gate end.
- **Q&A:**
    1. *Why is the poly mask aligned to active, not to the N-well?* The critical overlay is gate-to-active (it sets end-cap and contact spacing). The well edges are far from the gates.
    2. *Why is the poly mask considered the most critical mask of Flow A?* It sets the gate length, which controls drive current, speed, and threshold (short-channel effects); errors of tens of nm matter, while other masks tolerate much more.

### A28: Exposure
![cross-section](../figures/A/A28.svg)
- **Mask:** Mask 3 (clear field).
- **What happens:** Resist is exposed everywhere except under the gate and interconnect lines.
- **Why:** Latent image of the gate pattern.
- **How (typical):** i-line or g-line stepper, dose 100 to 200 mJ/cm²; linewidth controlled with focus-exposure matrices [Xiao; Quirk].
- **Watch out:** Proximity effects (isolated lines print differently than dense lines), focus variation over topography.
- **Q&A:**
    1. *A gate printed 10 % too long: effect on the transistor?* Drive current drops roughly in proportion to 1/L (long channel), so the circuit is slower; VT rises slightly (less short-channel lowering).
    2. *How does a BARC help this exposure?* It absorbs light reflected from the poly so that standing waves and reflective notching at LOCOS edges are suppressed, giving uniform gate linewidth.

### A29: Development
![cross-section](../figures/A/A29.svg)
- **Mask:** none (pattern from Mask 3).
- **What happens:** Exposed resist dissolves; resist lines remain over the gates and the poly interconnect.
- **Why:** Resist pattern for the poly etch.
- **How (typical):** TMAH 2.38 %, hard bake, after-develop inspection (critical-dimension SEM measurement of the gate resist line) [Xiao].
- **Watch out:** Resist line collapse or footing, CD out of specification.
- **Q&A:**
    1. *What is CD, and where is it measured after this step?* Critical dimension: the width of the smallest feature, here the resist gate line, measured by CD-SEM on test structures before etch so that the wafer can still be reworked.
    2. *After development, the gate resist line measures 1.7 µm instead of 1.6 µm. What is the next action?* Rework: strip the resist, recoat, and re-expose with a corrected dose; after the poly etch the error would be permanent.

### A30: Etch polysilicon
![cross-section](../figures/A/A30.svg)
- **Mask:** none (resist from Mask 3).
- **What happens:** An anisotropic plasma etch removes the poly where it is not covered. The etch stops on the thin gate oxide (in the active areas) and on the field oxide. Gates and poly lines remain with vertical sidewalls.
- **Why:** Defines gate length and interconnect. Anisotropy keeps the gate length equal to the printed resist length. High selectivity poly:oxide is needed because the gate oxide is only 15 to 70 nm.
- **How (typical):** In the 1980s: CF4/O2, SF6, or chlorinated fluorocarbons (CFCl3, CCl4) in RIE; later Cl2/HBr in high-density plasmas. Selectivity poly:oxide 10 to 30 in older, above 50 in newer chemistries; two-step main etch + over-etch [Xiao; Plummer; Wolf Vol. 1].
- **Watch out:** Stringers: poly left along the steep LOCOS edges where the vertical poly thickness is larger (needs enough over-etch); gate-oxide punch-through and silicon pitting in the source/drain area; notching; plasma charging damage to the gate oxide.
- **Q&A:**
    1. *Why do stringers form at the LOCOS edge?* On a slope the vertical thickness of a conformal film is t/cos θ, larger than on flat areas. An anisotropic etch timed for flat areas leaves a ribbon of poly along the step, which can short neighbouring lines.
    2. *The poly is 400 nm, gate oxide 20 nm, selectivity 25. Can a 50 % over-etch be done?* Over-etch removes 200 nm of poly equivalent; oxide loss = 200/25 = 8 nm, less than 20 nm, so yes, with margin.
    3. *Why must the etch be anisotropic?* An isotropic etch undercuts the resist by about the film thickness on each side (2 × 400 nm), which at a 1 µm gate would destroy the pattern.

### A31: Strip photoresist
![cross-section](../figures/A/A31.svg)
- **Mask:** none.
- **What happens:** Resist is removed; gates and poly interconnect stand on the oxide.
- **Why:** Clean surface for the source/drain masking.
- **How (typical):** O2 plasma ash, then piranha or RCA-type clean (no metal on the wafer yet) [Xiao].
- **Watch out:** Etch polymer (sidewall passivation) left on the gate sidewalls needs the wet clean; plasma charging of the gate oxide in the asher.
- **Q&A:**
    1. *Why can a wet piranha clean still be used here but not after A52?* Piranha dissolves aluminium; before metal deposition all surfaces are Si, oxide, nitride, or poly, which piranha does not attack.
    2. *Why is a wet clean added after the ash here?* To remove sidewall polymer and metal contamination from the poly etch before the next resist and implants; ash alone leaves inorganic residue.

---

## Part 4: Source and drain (A32 to A43)

### A32: Photoresist coating
![cross-section](../figures/A/A32.svg)
- **Mask:** none.
- **What happens:** Resist is spun over the patterned poly and soft-baked. It now covers gate steps as well as the LOCOS steps.
- **Why:** Implant mask for the n+ source/drain implant: it must protect the PMOS area and the pad region.
- **How (typical):** 1.0 to 1.5 µm positive resist; the high-dose, low-energy n+ implant is easily stopped by this thickness [Xiao].
- **Watch out:** Resist over tall gates is thinner; adhesion on poly.
- **Q&A:**
    1. *The n+ implant uses As at 80 keV (Rp ≈ 50 nm in Si). Why can the resist be thinner than for the well implant?* The range of 80 keV As is about 10 × smaller than that of 150 keV P, so a few hundred nm would already stop it; 1 µm gives a large margin.
    2. *What sets the minimum resist thickness for the n+ S/D implant mask?* Coverage: the resist must cover the poly gate steps and LOCOS edges completely on the PMOS side; stopping the low-energy As ions needs only a few hundred nm.

### A33: Mask 4 (n-source/drain) alignment
![cross-section](../figures/A/A33.svg)
- **Mask:** Mask 4, n+ source/drain select (often called NSD or N+ select). Dark field in this drawing: chrome over the PMOS area and the pad region, clear window over the NMOS region.
- **What happens:** Mask aligned to Mask 1/Mask 3 marks. No layer change.
- **Why:** Selects which active areas receive the n+ implant. The actual source/drain edges are defined by the poly gate and the LOCOS edge (self-aligned), so this mask is non-critical.
- **How (typical):** Overlay tolerance large (±0.5 to ±1 µm for this era), because the mask edge lies on field oxide [Xiao].
- **Watch out:** Misalignment that lets n+ reach the PMOS active area (counter-doping the p+ later) or that leaves part of the NMOS active area unimplanted.
- **Q&A:**
    1. *Why is a "select" mask non-critical even though it defines source and drain?* The implanted area is limited by the gate poly and the field oxide, which block the ions. The resist edge only needs to land somewhere on the field oxide between NMOS and PMOS.
    2. *Which other region usually also gets this n+ implant?* The N-well contact (well tap), so that the metal VDD connection to the well is ohmic. (Not drawn in this cross-section.)

### A34: Exposure
![cross-section](../figures/A/A34.svg)
- **Mask:** Mask 4 (dark field).
- **What happens:** The resist over the NMOS region is exposed.
- **Why:** Latent image of the n+ implant window.
- **How (typical):** g-line/i-line stepper or projection aligner, standard dose [Xiao].
- **Watch out:** Light reflection from the poly gate sidewalls can expose resist outside the window (minor here, since the edge lands on LOCOS).
- **Q&A:**
    1. *Why does exposure-dose accuracy matter less on this layer than on Mask 3?* The linewidth of an implant window is not critical; only full clearing of the resist in the window matters.
    2. *Why are exposure errors on this layer less harmful than on the poly layer?* The window edge falls on field oxide and the source/drain edges are set by the gate and LOCOS (self-alignment), so small CD or dose errors do not change the device.

### A35: Development
![cross-section](../figures/A/A35.svg)
- **Mask:** none (pattern from Mask 4).
- **What happens:** The NMOS region is uncovered; resist remains on the PMOS side and the pad region.
- **Why:** Implant mask ready.
- **How (typical):** TMAH 2.38 %, hard bake 110 to 130 °C (heavy implant follows) [Xiao].
- **Watch out:** Resist scum on the NMOS active area would block part of the dose and raise source/drain resistance.
- **Note on the slides:** the lecture slides number three different steps "35".
- **Q&A:**
    1. *Why does a high-dose implant require a harder resist than a low-dose one?* Total energy deposited (dose × energy) heats the resist; at 10¹⁵ to 10¹⁶ cm⁻² the resist can flow or reticulate unless it is hard-baked or UV-cured.
    2. *What is checked at inspection after this development?* That the window is fully open over the NMOS active area (no scum) and that the resist edge lands on field oxide (overlay).

### A36: n+ S/D implantation (phosphorus or arsenic)
![cross-section](../figures/A/A36.svg)
- **Mask:** none (resist from Mask 4; gate poly and LOCOS self-align the implant).
- **What happens:** A high dose of arsenic (or phosphorus) passes through the thin gate oxide into the NMOS active area on both sides of the gate. The gate poly blocks the channel; the field oxide blocks the field; the resist blocks the PMOS side. The poly gate itself is also doped n+. The figure shows the shallow as-implanted n+ source and drain.
- **Why:** Forms the NMOS source and drain, self-aligned to the gate, so overlap capacitance is small and the channel length equals the gate length (minus lateral diffusion).
- **How (typical):** As+ about 1×10¹⁵ to 5×10¹⁵ cm⁻², 30 to 100 keV; or P+ at similar dose and 30 to 80 keV (P was common at 3 µm, As became standard as junctions got shallower) [Xiao; Plummer; Wolf Vol. 2]. High-current implanter.
- **Watch out:** Amorphization of the silicon (heavy As), channeling (tilt 7°), resist outgassing, shadowing by tall gates at tilt, implant through too-thin gate oxide (fine) versus resist residue (blocked).
- **Q&A:**
    1. *Why did arsenic replace phosphorus for n+ source/drain?* As is heavier, so at the same energy its range is shorter and its profile steeper; its diffusivity is lower, giving shallower junctions after anneal, which reduces short-channel effects.
    2. *What does "self-aligned" mean here, and what does it save?* The source/drain edge is set by the gate edge, not by a separate mask alignment. It removes the overlay error between gate and source/drain, so the gate does not need a large overlap: smaller devices, lower capacitance.
    3. *A dose of 3×10¹⁵ cm⁻² As is implanted into a 0.1 µm deep junction. Approximate the average doping.* 3×10¹⁵ / 1×10⁻⁵ cm = 3×10²⁰ cm⁻³ (near the solid solubility of As).

### A37: Strip photoresist
![cross-section](../figures/A/A37.svg)
- **Mask:** none.
- **What happens:** Resist is removed; n+ regions remain in the NMOS active area.
- **Why:** Prepare for the p+ masking.
- **How (typical):** After high-dose implants the resist crust is hard: O2 plasma ash with careful temperature ramp, or ash + piranha/SC-1 wet clean [Xiao; Quirk].
- **Watch out:** Resist popping (see A19); residues containing implanted As.
- **Q&A:**
    1. *Why is resist removal after a 10¹⁵ cm⁻² implant harder than after a 10¹² cm⁻² implant?* High doses cross-link and carbonize the top of the resist into a crust that resists both solvents and low-temperature ashing.
    2. *Why might a fab use a wet strip only (no ash) after a high-dose implant?* To avoid resist popping and implanter-metal residues baked in by plasma heating; some fabs use sulphuric/peroxide or special strippers instead.

### A38: Photoresist coating
![cross-section](../figures/A/A38.svg)
- **Mask:** none.
- **What happens:** New resist covers the wafer.
- **Why:** Implant mask for the p+ source/drain.
- **How (typical):** As A32 [Xiao].
- **Watch out:** As A32.
- **Q&A:**
    1. *Why can the n+ and p+ implants not use one combined resist step?* Each implant needs the opposite region to be covered; with a single resist layer one of the two device types would always be open.
    2. *Does this resist need to be as thick as the N-well implant resist?* No; boron S/D implants at 10 to 30 keV have ranges of only about 0.1 µm, so a normal 1 µm resist blocks them easily.

### A39: Mask 5 (p-source/drain) alignment and exposure
![cross-section](../figures/A/A39.svg)
- **Mask:** Mask 5, p+ source/drain select (PSD). Dark field: clear window over the N-well (PMOS) region, chrome over NMOS and the pad region.
- **What happens:** Alignment and exposure in one step: the resist over the PMOS region is exposed.
- **Why:** Selects the PMOS active area for the boron implant. As in Mask 4, the gate and field oxide self-align the actual source/drain edges.
- **How (typical):** Stepper or projection aligner; overlay tolerance similar to Mask 4 [Xiao]. Some flows produce this mask as the inverse of Mask 4 (same data, opposite tone).
- **Watch out:** Overlap or gap between the n+ and p+ select masks at the N-well edge (at a well tap/butted contact this matters).
- **Q&A:**
    1. *Could the p+ implant be done without a mask, as a blanket implant after the n+ implant?* Only if the n+ dose is high enough to overcompensate the p+ dose in the NMOS area ("maskless p+"). It saves a mask but increases n+ junction capacitance and resistance, so most flows use Mask 5.
    2. *Which edges of the p+ source and drain are defined by this mask?* None of the device edges: the gate and LOCOS define them; the mask only selects which active areas are open (PMOS).

### A40: Development
![cross-section](../figures/A/A40.svg)
- **Mask:** none (pattern from Mask 5).
- **What happens:** The PMOS region is uncovered; resist protects the NMOS and pad regions.
- **Why:** Boron implant mask ready.
- **How (typical):** TMAH 2.38 %, hard bake [Xiao].
- **Watch out:** As A35.
- **Q&A:**
    1. *What inspection is done after this development?* Overlay and visual inspection of the window; the window must expose all of the PMOS active area.
    2. *What happens to the PMOS gate during the next implant?* It is open to the boron beam and receives a high boron dose on top of its n+ doping; the n+ doping (higher) dominates, so the gate stays n-type in Flow A.

### A41: p+ S/D implantation (boron)
![cross-section](../figures/A/A41.svg)
- **Mask:** none (resist from Mask 5; gate and LOCOS self-align).
- **What happens:** Boron enters the PMOS active area through the gate oxide on both sides of the PMOS gate, forming p+ source and drain. The PMOS gate poly (already n+) receives boron too, but the n+ doping dominates.
- **Why:** Forms the PMOS source and drain, self-aligned to the gate.
- **How (typical):** B+ at 10 to 30 keV or BF2+ at 30 to 70 keV, dose about 1×10¹⁵ to 5×10¹⁵ cm⁻² [Xiao; Plummer]. BF2 gives a shallower profile because the boron carries only 11/49 of the ion energy.
- **Watch out:** Boron channels easily (light ion): tilt and screen oxide are important; boron diffuses fast, so the junction deepens in the anneal; transient enhanced diffusion.
- **Q&A:**
    1. *What energy does the boron atom carry in a 49 keV BF2+ implant?* 49 × 11/49 = 11 keV.
    2. *Why are PMOS junctions typically deeper than NMOS junctions in this era?* Boron diffuses faster than arsenic and channels more, so after the same anneal the p+ junction is deeper.

### A42: Strip photoresist
![cross-section](../figures/A/A42.svg)
- **Mask:** none.
- **What happens:** Resist removed. Both n+ and p+ regions exist, still as implanted (damaged, not yet electrically active).
- **Why:** Prepare for the anneal; resist must never enter a furnace.
- **How (typical):** O2 ash + wet clean as in A37 [Xiao].
- **Watch out:** As A37.
- **Q&A:**
    1. *Why are the implanted regions not yet conductive?* Most dopant atoms sit on interstitial sites, and heavy implants amorphize the silicon. Only after annealing do they move to substitutional sites and the lattice regrow.
    2. *Why is the anneal done after both S/D implants instead of after each?* One anneal activates both and limits the total thermal budget; separate anneals would diffuse the first junction twice.

### A43: Anneal (dopant activation)
![cross-section](../figures/A/A43.svg)
- **Mask:** none.
- **What happens:** Heat repairs the implant damage (amorphous layers regrow by solid-phase epitaxy), activates the dopants, and drives the junctions a little deeper and slightly under the gate edges.
- **Why:** Low sheet resistance and low junction leakage need full activation and damage removal. A small lateral diffusion under the gate ensures the channel connects to the source/drain (gate overlap).
- **How (typical):** Furnace 900 to 1000 °C, 15 to 60 min in N2, in the 1980s; RTP (1000 to 1100 °C, seconds) appeared at the end of the decade [Xiao; Plummer]. In many real flows of this era the anneal is combined with the BPSG reflow (A46).
- **Watch out:** Too much thermal budget: junctions too deep, short-channel effects; too little: residual damage, leakage, high resistance. Transient enhanced diffusion of boron.
- **Q&A:**
    1. *Why do short-channel devices need a low thermal budget?* Lateral diffusion of source and drain under the gate shortens the effective channel; deeper junctions also increase drain-induced barrier lowering.
    2. *What is solid-phase epitaxial regrowth?* An amorphized silicon layer recrystallizes from the crystalline substrate upward at 550 to 650 °C and above, taking the substrate orientation and placing dopants on lattice sites.

---

## Part 5: Contact, metal, and passivation (A44 to A60)

### A44: LPCVD barrier nitride
![cross-section](../figures/A/A44.svg)
- **Mask:** none.
- **What happens:** A thin conformal nitride film covers the whole wafer: gates, source/drain, field oxide.
- **Why:** BPSG (next step) contains boron and phosphorus; during reflow they would diffuse into the source/drain regions and the gates and shift the doping. The nitride blocks that diffusion (and also mobile ions and moisture). Some flows use an undoped CVD oxide (USG) liner instead [Xiao; Wolf].
- **How (typical):** LPCVD SiH2Cl2 + NH3 at 700 to 800 °C, about 50 to 100 nm; a thin USG liner below it in some flows [Xiao].
- **Watch out:** The nitride must be removed in the contact etch (needs a nitride-capable etch chemistry), and its stress can crack over steep topography.
- **Q&A:**
    1. *Name two reasons why boron diffusing from BPSG into an n+ drain would be harmful.* It counter-dopes the n+ region (higher contact resistance) and changes the junction profile; boron reaching the gate oxide can also shift VT.
    2. *Sources differ: nitride or undoped oxide as BPSG barrier?* Xiao's flow uses nitride; many fabs used a USG (TEOS) liner because nitride adds stress and complicates the contact etch. Both block dopant diffusion; nitride is the better barrier.

### A45: CVD BPSG
![cross-section](../figures/A/A45.svg)
- **Mask:** none.
- **What happens:** Borophosphosilicate glass deposits over the whole wafer. As deposited it follows the topography (gates, LOCOS) with bumps and valleys.
- **Why:** BPSG is the pre-metal dielectric (PMD): it isolates the poly from the metal and the active areas from the metal. Its boron and phosphorus lower the glass-flow temperature, so it can be smoothed by reflow (A46). Phosphorus also getters sodium.
- **How (typical):** APCVD or SACVD (SiH4 or TEOS + O2/O3 with TMB/TMPi or B2H6/PH3) at 400 to 480 °C, or PECVD; B 2 to 5 wt%, P 3 to 6 wt%; 0.5 to 1.0 µm [Xiao; Wolf Vol. 1; Quirk].
- **Watch out:** Too much B or P: the glass becomes hygroscopic, forms boric/phosphoric acid crystals and corrodes Al; too little: poor flow. Voids between closely spaced gates.
- **Q&A:**
    1. *Why add phosphorus to the glass besides lowering the flow temperature?* P in glass traps (getters) mobile Na⁺ ions so they cannot drift to the gate oxide.
    2. *What happens if P exceeds about 6 to 8 wt%?* The glass absorbs moisture, forms phosphoric acid, and corrodes the aluminium lines later.

### A46: BPSG reflow
![cross-section](../figures/A/A46.svg)
- **Mask:** none.
- **What happens:** At high temperature the glass softens and flows under surface tension: sharp corners round, valleys fill partly, and the surface becomes smoother (but not flat).
- **Why:** Smooth slopes let the next resist coat evenly and let the sputtered metal cover steps without thinning or breaking. It also tapers the top edges of the contact holes if reflow is repeated after contact etch (some flows do this).
- **How (typical):** 850 to 950 °C, 20 to 30 min in N2 or steam (steam lowers the flow temperature), or RTP 1000 to 1100 °C for seconds [Xiao; Wolf Vol. 1].
- **Watch out:** The reflow thermal budget also diffuses the source/drain dopants; incomplete flow leaves sharp steps; local planarization only (not global, unlike CMP in Flow B).
- **Q&A:**
    1. *Why is reflow only "local" planarization?* The glass flows over distances of a few µm; large height differences over long distances (dense vs sparse areas) remain. CMP is needed for global planarity.
    2. *Why does a steam ambient lower the reflow temperature?* Water breaks Si-O-Si bonds in the glass network and lowers its viscosity.

### A47: Photoresist coating
![cross-section](../figures/A/A47.svg)
- **Mask:** none.
- **What happens:** Resist spun on the reflowed BPSG.
- **Why:** Etch mask for the contact holes.
- **How (typical):** 1.0 to 1.5 µm positive resist; resist must survive the long oxide etch [Xiao].
- **Watch out:** Remaining topography causes resist thickness variation and focus problems for small holes.
- **Q&A:**
    1. *Why is the smoothness obtained in A46 directly useful here?* Even resist thickness gives even exposure and uniform contact size; sharp steps would give resist thinning and holes that do not open.
    2. *Why is the reflowed BPSG an easier surface for resist than the as-deposited BPSG?* Its slopes are gentle and corners rounded, so the resist thickness varies less, giving uniform exposure of the contact holes.

### A48: Mask 6 (contact) exposure
![cross-section](../figures/A/A48.svg)
- **Mask:** Mask 6, contact. Dark field: mostly chrome with small clear squares at each contact (alignment and exposure in one step).
- **What happens:** Resist above the contact positions over the n+ and p+ regions is exposed. (Contacts to poly gates are in other planes of the layout and are not drawn.)
- **Why:** Defines where metal touches silicon and poly.
- **How (typical):** Stepper, overlay to active and poly; contact size 1 to 3 µm in this era [Xiao].
- **Watch out:** Contact overlapping the gate or the field oxide edge (shorts or leakage); small holes needing higher dose (dense/isolated bias).
- **Q&A:**
    1. *Why is the contact mask dark field?* Contacts are small isolated openings in a large protected area; drawing them as clear squares on chrome means only a few per cent of the mask is clear, which also reduces defects printing in the large area.
    2. *Why are contact holes often exposed with a slightly higher dose than lines?* Small isolated holes receive less light intensity at the image centre; extra dose ensures they clear to the bottom.

### A49: Development
![cross-section](../figures/A/A49.svg)
- **Mask:** none (pattern from Mask 6).
- **What happens:** Exposed resist dissolves; small openings reach the BPSG over the source/drain regions.
- **Why:** Mask for the contact etch.
- **How (typical):** TMAH 2.38 %, hard bake, CD inspection of hole size [Xiao].
- **Watch out:** Holes not fully open at the bottom (scum); these become "missing contacts" (open circuit).
- **Q&A:**
    1. *How can one detect a missing contact after development?* Optical or SEM inspection of test holes; electrically later by contact-chain resistance tests.
    2. *A contact hole develops but is 0.2 µm smaller than drawn. What is the consequence?* Higher contact resistance and worse Al step coverage (deeper relative hole); it may also fail to open after etch: rework before etching.

### A50: Contact etch
![cross-section](../figures/A/A50.svg)
- **Mask:** none (resist from Mask 6).
- **What happens:** A short wet (isotropic) etch widens the top of each hole, then an anisotropic dry etch goes through BPSG, the barrier nitride, and the thin oxide down to the silicon. The result is a "wine-glass" contact: tapered top, straight bottom.
- **Why:** The opening lets the metal reach the source/drain silicon. The taper improves the step coverage of the sputtered aluminium (A52), which was a major yield problem in the 1980s.
- **How (typical):** Wet BHF partial etch, then RIE with CF4/CHF3/Ar (oxide) and a nitride step; selectivity oxide:Si about 10 to 30, stop on silicon with short over-etch [Xiao; Plummer; Wolf Vol. 1].
- **Watch out:** Under-etch (oxide left in the hole: open contact); over-etch into the silicon (shallow junction damaged, leakage); polymer residue at the bottom; contact sizes differ between n+ and p+ or between holes over field and active (etch depth differs).
- **Q&A:**
    1. *Why combine a wet and a dry etch instead of using only one?* Wet alone undercuts too much and makes holes too large; dry alone gives vertical walls with poor Al step coverage. The combination gives a controlled taper with a well-defined bottom size.
    2. *The BPSG is 0.8 µm thick over source/drain but 0.5 µm over a gate (in another contact). What does this mean for the etch?* The shallow contacts are over-etched while the deep ones finish; the selectivity to Si and poly must handle the extra 0.3 µm equivalent etch time.

### A51: Strip photoresist
![cross-section](../figures/A/A51.svg)
- **Mask:** none.
- **What happens:** Resist removed; open contact holes reach the n+ and p+ silicon.
- **Why:** Clean holes before metal deposition.
- **How (typical):** O2 ash plus wet clean, then a short HF dip immediately before metal deposition to remove the native oxide at the contact bottom [Xiao; Quirk].
- **Watch out:** Native oxide regrowth in the holes increases contact resistance; HF dip widens the holes slightly and attacks BPSG.
- **Q&A:**
    1. *Why is the HF dip done just before loading into the sputter tool?* Native oxide regrows on bare silicon in air within minutes to hours; even 1 to 2 nm adds a large contact resistance.
    2. *Why is there no piranha clean after this resist strip?* There is no metal yet, so piranha could be used; but HF in the cleans would widen the contact holes and attack BPSG, so a dilute, short pre-metal clean is preferred.

### A52: Metal deposition (Al-Cu-Si sputtering)
![cross-section](../figures/A/A52.svg)
- **Mask:** none.
- **What happens:** An aluminium alloy film is sputtered over the wafer. It is thick on flat surfaces and thinner on the contact sidewalls (sputtering is line-of-sight); it fills the contact partly and leaves a dimple above it.
- **Why:** The single metal layer wires the transistors together (VSS, VDD, output) and forms the bond pad.
    - Si (about 1 %) saturates the Al with silicon so it does not dissolve silicon from the contacts during alloying: prevents junction spiking.
    - Cu (about 0.5 to 4 %) segregates at grain boundaries and greatly improves electromigration resistance.
- **How (typical):** DC magnetron sputtering, Ar 2 to 10 mTorr, wafer heated to 150 to 300 °C, thickness 0.5 to 1.2 µm [Xiao; Wolf Vol. 1; Campbell].
- **Watch out:** Poor step coverage in contacts (cracks, voids, high current density at the thin sidewall); Si precipitates at the contact (nodules, raise contact resistance); hillocks; spiking if Si is missing.
- **Q&A:**
    1. *Explain junction spiking.* At 400 to 450 °C silicon dissolves into aluminium and diffuses away along the grain boundaries; aluminium fills the voids in the silicon and forms spikes that can penetrate a shallow junction and short it to the well or substrate.
    2. *Why does copper improve electromigration lifetime of Al lines?* Cu precipitates (Al2Cu) at grain boundaries and blocks the fast grain-boundary diffusion of Al atoms driven by the electron wind.
    3. *Step coverage is 40 % in a contact. Line current gives 1×10⁵ A/cm² on the flat. Current density at the sidewall?* About 1×10⁵/0.4 = 2.5×10⁵ A/cm²; electromigration lifetime (Black's equation, n ≈ 2) drops by about 6 ×.

### A53: Photoresist coating
![cross-section](../figures/A/A53.svg)
- **Mask:** none.
- **What happens:** Resist is spun on the aluminium; it fills the dimples above the contacts.
- **Why:** Etch mask for the metal lines.
- **How (typical):** 1.0 to 1.5 µm; often with an anti-reflective coating because Al is highly reflective (TiN ARC became standard later, see Flow B) [Xiao].
- **Watch out:** Reflective notching at metal steps (Al reflects about 90 % of UV), causing line necking.
- **Q&A:**
    1. *Why is aluminium a difficult surface for lithography?* Its high reflectivity and grainy surface scatter light into the resist, causing notches and linewidth variation; an ARC absorbs the reflected light.
    2. *What problem do the contact dimples create for this coating?* Resist pools in the dimples (thicker) and is thinner over steps, so exposure and linewidth vary near contacts.

### A54: Mask 7 (metal) exposure
![cross-section](../figures/A/A54.svg)
- **Mask:** Mask 7, metal. Clear field: chrome lines define VSS, output, VDD lines and the bond pad (alignment and exposure in one step).
- **What happens:** Resist is exposed everywhere except over the metal lines.
- **Why:** Defines the interconnect.
- **How (typical):** Stepper, alignment to the contact mask, metal must overlap each contact (enclosure) [Xiao].
- **Watch out:** Insufficient contact enclosure due to overlay error: the etch attacks the metal in the contact, causing an open or high-resistance contact.
- **Q&A:**
    1. *Why must metal enclose the contact by a margin in the design rules?* If the line edge falls inside the contact, the metal etch removes metal from the contact hole; the enclosure absorbs overlay and linewidth errors.
    2. *Why does the metal mask have relaxed rules over the field compared with the poly mask?* Metal pitch is larger and its width is not a device parameter; only spacing (shorts), enclosure of contacts, and width for current matter.

### A55: Development
![cross-section](../figures/A/A55.svg)
- **Mask:** none (pattern from Mask 7).
- **What happens:** Exposed resist dissolves; resist lines remain over the metal lines.
- **Why:** Etch mask for the aluminium.
- **How (typical):** TMAH; note that TMAH etches aluminium slightly, so development time is controlled; hard bake [Xiao; Quirk].
- **Watch out:** Developer attack of Al (pitting), resist residues between lines (bridging after etch).
- **Q&A:**
    1. *Why can a basic developer harm the exposed aluminium?* Al is amphoteric: its thin native oxide dissolves in strong base, and the metal then etches.
    2. *What defect would a development residue between two metal lines cause after etch?* A bridge: the residue masks the Al etch and leaves metal connecting the lines (short).

### A56: Etch metal
![cross-section](../figures/A/A56.svg)
- **Mask:** none (resist from Mask 7).
- **What happens:** Anisotropic plasma etch removes the Al-Cu-Si between lines, stopping on BPSG. Metal lines with near-vertical sidewalls remain.
- **Why:** Separates the lines (VSS, output, VDD, pad).
- **How (typical):** Chlorine chemistry: Cl2/BCl3 (BCl3 removes the native Al2O3 and scavenges water), often with CHF3 or N2 for sidewall passivation; Cu residues need extra over-etch or physical bombardment because CuCl is not volatile [Xiao; Plummer; Wolf Vol. 1].
- **Watch out:**
    - Post-etch corrosion: chlorine left in the resist and sidewalls forms HCl with moisture and attacks the Al; prevented by an in-situ CF4/O2 plasma treatment and immediate resist strip and water rinse.
    - Residues ("stringers") at steps, Si nodules left as residue, bridging between lines.
- **Q&A:**
    1. *Why is BCl3 added to Cl2?* Native Al2O3 does not etch in Cl2; BCl3 reduces the oxide and also getters water vapour in the chamber.
    2. *Why is aluminium not etched with fluorine?* AlF3 is not volatile; AlCl3 is volatile at process conditions.
    3. *Why is the time between metal etch and resist strip limited?* Residual chlorine starts corroding the lines within minutes to hours in humid air.

### A57: Strip photoresist
![cross-section](../figures/A/A57.svg)
- **Mask:** none.
- **What happens:** Resist removed; patterned aluminium lines with dimples over the contacts remain on BPSG.
- **Why:** Clean metal surface before passivation.
- **How (typical):** O2 plasma ash (often combined with the de-chlorination plasma), then a solvent-based stripper or water rinse; **no piranha, no SC-1** because they dissolve aluminium [Xiao; Quirk]. In most real flows an alloy (sinter) anneal at 400 to 450 °C in forming gas (N2/H2) follows here or after passivation, to lower contact resistance and passivate interface traps with hydrogen.
- **Watch out:** Resist and polymer residue, corrosion, hillocks forming during later heating.
- **Q&A:**
    1. *Name the resist strip method that is safe on aluminium and one that is not.* Safe: O2 plasma ash with organic or amine-free solvent stripper. Not safe: piranha (H2SO4/H2O2) or SC-1 (NH4OH/H2O2), which etch Al.
    2. *What does the forming-gas sinter do?* Hydrogen diffuses to the Si/SiO2 interface and passivates dangling bonds (lower interface-trap density); the Al reacts slightly with the native oxide at the contact, lowering contact resistance.

### A58: CVD USG (passivation 1)
![cross-section](../figures/A/A58.svg)
- **Mask:** none.
- **What happens:** An undoped silicon oxide film deposits over the metal lines and BPSG; deposition is partly conformal, so the oxide follows the lines and dimples.
- **Why:** The first passivation layer is a stress buffer between the hard nitride and the soft aluminium, and it adds insulation. (Some flows use PSG here for sodium gettering.)
- **How (typical):** PECVD (SiH4 + N2O or TEOS + O2) or APCVD at 300 to 400 °C, below about 450 °C because of the aluminium; 0.3 to 0.5 µm [Xiao; Quirk].
- **Watch out:** Temperature above about 450 °C causes Al hillocks and junction spiking; voids between closely spaced lines; poor step coverage at line edges.
- **Q&A:**
    1. *Why must every step after A52 stay below about 450 °C?* Al and Si interdiffuse (spiking), Al forms hillocks, and the alloy can even approach the Al-Si eutectic at 577 °C.
    2. *Why is USG rather than BPSG used as the first passivation layer?* BPSG would need reflow at 850 to 950 °C, impossible over aluminium; its boron and phosphorus could also form acids with moisture and corrode Al.

### A59: CVD silicon nitride (passivation 2)
![cross-section](../figures/A/A59.svg)
- **Mask:** none.
- **What happens:** A PECVD nitride layer covers everything.
- **Why:** The final barrier: it blocks moisture and mobile ions (Na⁺) and is hard against scratches during dicing, handling, and packaging. Without it: corrosion of Al, VT drift, mechanical damage.
- **How (typical):** PECVD SiH4 + NH3 (+ N2) at 300 to 400 °C, 0.5 to 1.0 µm, film contains hydrogen, stress tuned by RF power and frequency [Xiao; Quirk; Campbell].
- **Watch out:** High stress cracks the film over sharp topography; hydrogen from the film can affect hot-carrier reliability; pinholes.
- **Note on the slides:** the slide says "Nitrate"; the material is silicon nitride (Si3N4), not a nitrate.
- **Q&A:**
    1. *Why PECVD and not LPCVD nitride here?* LPCVD nitride needs 700 to 800 °C, far above the 450 °C aluminium limit. PECVD uses plasma energy to react at 300 to 400 °C.
    2. *Why two layers (USG + nitride) and not only nitride?* Nitride alone has high stress on the Al and can crack or cause Al voiding; the USG underlayer buffers the stress.

### A60: Bond-pad opening (implied step)
![cross-section](../figures/A/A60.svg)
- **Mask:** An extra mask, labelled "8*" in the figure: bond pad. Dark field, clear windows over the pads. *Implied:* the lecture's 7-mask list stops at passivation, but without this step the chip cannot be wired to its package.
- **What happens:** Resist is coated and patterned with the pad mask; the nitride and USG over the pad are etched down to the aluminium; resist is stripped. The figure shows the final state after resist strip: the aluminium pad is exposed, everything else stays passivated.
- **Why:** Wire bonding (Au or Al wires) needs bare metal. All other areas must stay passivated.
- **How (typical):** Resist 1 to 2 µm; dry etch with CF4/O2 or CHF3/O2 for nitride and oxide, stopping on Al; then O2 ash + solvent strip; pad size about 75 to 125 µm square in this era [Xiao; Quirk]. Some flows count this as part of the 7 masks only if the poly or another layer is merged; most real 1-metal processes had 8 masks with the pad mask.
- **Watch out:** Over-etch into Al (fluorine forms AlF3 on the pad: poor bondability), residue on pads, passivation cracks at the pad edge.
- **Q&A:**
    1. *Why is this step required even though it is missing from the lecture list?* The passivation covers the whole wafer; the package wires must touch metal, so openings over the bond pads are physically necessary.
    2. *Why do pads sit on field oxide (or on thick dielectric) and not on active area?* The bonding force can crack the dielectric under the pad; on field oxide a crack only damages oxide, not transistors.
    3. *Count the masks of Flow A including the pad mask.* Active, N-well, poly, n+ select, p+ select, contact, metal, pad: 8.
