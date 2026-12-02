# Flow B: CMOS with STI, Ti salicide, W plugs, 4-layer Al-Cu (1990s)

**Era and scale.** Feature sizes 0.8 µm down to 0.18 µm, 150 mm moving to 200 mm (300 mm at the very end of the decade), 18 masks, four aluminium layers. Hong Xiao (2nd ed.) Ch. 14 describes this flow; every figure is redrawn from the `xsection` model.

**What changed compared with Flow A** (details in [comparison.md](comparison.md)):
- shallow trench isolation (STI) instead of LOCOS: no bird's beak, flat surface;
- epitaxial wafer and twin wells (separate N- and P-well);
- separate VT adjust implants for NMOS and PMOS;
- lightly doped drains (LDD) with oxide sidewall spacers;
- self-aligned titanium silicide (salicide) on source, drain, and gate;
- tungsten plugs in contacts and vias;
- chemical mechanical polishing (CMP) to planarize every dielectric;
- four Al-Cu metal levels.

**Layout of every figure.** NMOS in the P-well on the left, PMOS in the N-well on the right, STI between them and at both edges, a poly local-interconnect line on the middle STI. The inverter is wired as in Flow A: VSS (left), output (middle), VDD (right). The right part of Metal 4 is drawn as the bond pad. Lateral sizes are schematic: the gate is drawn 0.6 µm long so that it stays visible next to four metal levels; vertical exaggeration ×3, thin films enlarged.

**Numbers.** As in Flow A, every non-universal number is *typical* and given as a range. The 0.8 µm and 0.18 µm ends of this decade differ a lot (gate oxide, for example, goes from about 15 nm to about 3 nm); where it matters the step says which end a number applies to.

**References** (short keys as in Flow A): [Xiao], [Plummer], [Campbell], [Quirk], [Wolf], [Sze]. Full list in [flow-A-locos.md](flow-A-locos.md). Unit processes: [docs/modules](modules/index.md). Masks: [masks.md](masks.md).

---

## Part 1: Substrate and twin wells (B1 to B6)

### B1: Epitaxial deposition (P-epi on P-wafer)
![cross-section](../figures/B/B1.svg)
- **Mask:** none.
- **What happens:** A single-crystal p-type silicon layer grows on the p-type wafer by chemical vapour deposition. The new layer continues the crystal of the wafer (epitaxy), so the drawing shows the same material (Si) with a P-epi doping label. All transistors are later built in this layer.
- **Why:**
    - Latch-up: with a heavily doped p+ wafer under a lightly doped epi layer, the substrate resistance in the parasitic thyristor (PNPN) is very small, so the parasitic NPN cannot turn on easily.
    - Quality: the epi layer is free of the oxygen precipitates and crystal-originated pits (COPs) of Czochralski wafers, which improves gate-oxide integrity.
    - Control: epi doping and thickness are set independently from the wafer.
- **How (typical):** SiH2Cl2 or SiHCl3 in H2, 1000 to 1150 °C, atmospheric or reduced pressure single-wafer or batch reactor, B2H6 doping; epi a few µm thick (about 2 to 5 µm), about 10 Ω·cm, on a p+ wafer of about 0.01 to 0.02 Ω·cm [Xiao; Plummer; Wolf Vol. 1]. An HCl or H2 bake at about 1100 to 1150 °C removes native oxide first.
- **Watch out:** Stacking faults and slip from particles or temperature gradients; autodoping (boron from the p+ wafer re-deposits into the epi); out-diffusion of the p+ wafer doping into the epi during later hot steps narrows the lightly doped layer.
- **Q&A:**
    1. *Why does a p+ substrate under p-epi improve latch-up immunity?* Latch-up needs a voltage drop of about 0.6 V across the substrate (or well) resistance to forward-bias a parasitic base-emitter junction. A low-resistivity substrate keeps that drop small for the same injected current.
    2. *What is autodoping?* Dopant evaporates from the heavily doped wafer (front edge, back side) into the gas and re-incorporates into the growing epi layer, raising its doping near the interface. A backside oxide seal and low-pressure growth reduce it.
    3. *Why grow at 1000 to 1150 °C, and why do later generations lower this?* High temperature gives clean, defect-free growth from chlorosilanes. Later processes use lower temperatures (and silane or SiGe chemistries) to limit dopant diffusion and wafer slip.

### B1a: Pad oxide + nitride, which the well implants pass through (implied step)
![cross-section](../figures/B/B1a.svg)
- **Mask:** none. *Implied:* the slide list starts the wells directly, but the slides show the implants entering through a pad oxide and nitride.
- **What happens:** A thin pad oxide is grown and a thin LPCVD nitride is deposited over the whole wafer.
- **Why:** The pair protects the clean epi surface during the two well-lithography loops, works as a screen against contamination and channeling during the well implants, and (in some versions of the flow) is reused as the CMP stop. Here it is stripped after the well drive-in (B6) and a fresh pad oxide and nitride are made for STI (B7).
- **How (typical):** Pad oxide dry O2 at 900 to 1000 °C, 10 to 20 nm; LPCVD nitride 700 to 800 °C, 50 to 150 nm [Xiao; Wolf].
- **Watch out:** Film thickness enters the implant range calculation directly; non-uniformity shifts the well profile.
- **Q&A:**
    1. *Why strip and regrow these films instead of reusing them for STI?* After two implants and two resist strips, the films are damaged and contaminated. STI needs a high-quality nitride CMP stop of well-defined thickness.
    2. *Why is nitride, not oxide alone, used here?* Nitride resists the HF and resist-strip steps of two lithography loops and is a uniform screen; an oxide alone would be thinned by every clean, changing the implant depth.

### B2: Mask 1 N-well: PR coat, align/expose, develop
![cross-section](../figures/B/B2.svg)
- **Mask:** Mask 1, N-well. Dark field: clear window over the PMOS half.
- **What happens:** Resist is coated, exposed through Mask 1, and developed. The N-well region (right) is open; the P-well region (left) is covered.
- **Why:** First mask of the flow: it also prints the alignment marks for all later layers (Flow C uses a separate Mask 0 for this).
- **How (typical):** Thick i-line resist (about 1.5 to 3 µm) because the well implant has high energy; KrF DUV steppers came in for critical layers in the mid-1990s, but well masks stayed on i-line [Xiao; Quirk].
- **Watch out:** Resist must stop high-energy ions: check Rp + 4 to 6 ΔRp in resist against the thickness.
- **Q&A:**
    1. *Phosphorus at 400 keV has a range of about 0.5 µm in Si and about 1 µm in resist. What resist thickness is safe?* With ΔRp of about 0.15 to 0.2 µm in resist, Rp + 6 ΔRp ≈ 2 µm; about 2.0 to 2.5 µm resist.
    2. *Why is the N-well window placed with its edge under the future STI?* A well edge under an active area would create a junction inside the transistor region; under STI, overlay errors and lateral diffusion are harmless.

### B3: N-well implantation (phosphorus)
![cross-section](../figures/B/B3.svg)
- **Mask:** none (resist from Mask 1).
- **What happens:** Phosphorus passes through nitride and pad oxide into the open region; the resist stops it on the NMOS side. The as-implanted N-well forms below the surface.
- **Why:** Body of the PMOS. In 0.25 µm and later processes, several implants at different energies build a retrograde well: high doping deep down (latch-up, punch-through), low doping at the surface (mobility, low junction capacitance).
- **How (typical):** P+ about 1×10¹³ cm⁻² at a few hundred keV (often 300 to 700 keV for retrograde wells, using high-energy implanters), plus shallower channel-stop and punch-through implants; or a single implant of 100 to 200 keV followed by a drive-in in older versions [Xiao; Plummer; Wolf Vol. 3].
- **Watch out:** High-energy implants need thick resist and cause deep damage; dose and energy errors directly shift PMOS threshold and latch-up margin.
- **Q&A:**
    1. *What is a retrograde well, and why is it preferred?* A well whose doping peaks deep below the surface. It suppresses latch-up and punch-through where the depletion regions meet deep in the silicon while keeping the channel region lightly doped, and it needs almost no drive-in (low thermal budget).
    2. *Why does a high-energy implant reduce the need for a long drive-in?* The ions are already placed at the required depth; only a short anneal to remove damage and activate is needed.

### B4: Mask 2 P-well: PR coat, align/expose, develop
![cross-section](../figures/B/B4.svg)
- **Mask:** Mask 2, P-well. Dark field: clear window over the NMOS half (complement of Mask 1).
- **What happens:** The N-well resist is stripped, new resist is coated, exposed with Mask 2, and developed. Now the P-well region (left) is open.
- **Why:** A separate P-well lets the NMOS body doping be set independently of the substrate (twin-well CMOS).
- **How (typical):** As B2; Mask 2 is aligned to Mask 1 marks [Xiao].
- **Watch out:** Overlap or gap between the two well windows at the well boundary changes the doping there (compensation or a low-doped gap); the boundary lies under the middle STI.
- **Q&A:**
    1. *Some flows save Mask 2 by a self-aligned twin-well process. How?* After the N-well implant, a thick oxide is grown on the N-well region only (the nitride masks the rest); the oxide then blocks the P-well implant. The step height left behind is a drawback.
    2. *What is the drawback of the complementary masks for Mask 1 and Mask 2?* Two lithography loops and two reticles; any overlay error between them creates an overlap (counter-doped) or a gap (low-doped) band at the well boundary.

### B5: P-well implantation (boron)
![cross-section](../figures/B/B5.svg)
- **Mask:** none (resist from Mask 2).
- **What happens:** Boron enters the open left region; the as-implanted P-well forms.
- **Why:** Body doping of the NMOS; deep part for latch-up and punch-through control.
- **How (typical):** B+ about 1×10¹³ cm⁻² at about 150 to 300 keV for the deep well (retrograde), plus shallower implants [Xiao; Plummer].
- **Watch out:** Boron channels easily; tilt and screen films matter.
- **Q&A:**
    1. *Why is the boron energy lower than the phosphorus energy for a similar depth?* Boron is lighter (11 versus 31 amu), so at the same energy it travels farther; less energy is needed for the same projected range.
    2. *Why does the P-well dose need to exceed the P-epi doping by a large factor?* It must set the NMOS body doping (VT, punch-through) independently of the lightly doped epi, typically 10 to 100 × the epi concentration.

### B6: Strip PR, strip nitride/pad oxide, well drive-in/anneal
![cross-section](../figures/B/B6.svg)
- **Mask:** none. The drive-in/anneal is *implied* on the slide but always needed.
- **What happens:** Resist, nitride, and pad oxide are removed. An anneal activates the well dopants, repairs damage, and diffuses the wells (more for a conventional, less for a retrograde well).
- **Why:** Without anneal, implanted ions are inactive and the crystal is damaged; leakage and wrong VT would follow.
- **How (typical):** O2 ash + piranha for resist; H3PO4 for nitride; HF for pad oxide; furnace anneal 1000 to 1150 °C for 1 to several hours for conventional wells, or about 1000 °C for minutes to tens of minutes for retrograde wells [Xiao; Plummer].
- **Watch out:** Thermal budget: deeper and wider wells cost area; boron segregation into any oxide present.
- **Q&A:**
    1. *Name two reasons why the well anneal is done before STI.* The trench and its oxide fill would be stressed by a long high-temperature step (defects at trench corners), and the well profiles should be final before the VT and LDD implants.
    2. *A retrograde well needs much less drive-in than a conventional well. Why?* Its doping is placed at depth by high-energy implants; the anneal only activates and repairs damage, so little diffusion is wanted.

---

## Part 2: Shallow trench isolation (B7 to B12)

### B7: Pad oxidation, LPCVD nitride
![cross-section](../figures/B/B7.svg)
- **Mask:** none.
- **What happens:** Fresh pad oxide and nitride are formed over the whole wafer.
- **Why:** Nitride is the hard mask for the trench etch and the polish stop for STI CMP (B11). The pad oxide buffers nitride stress and is the etch stop for the hot-phosphoric nitride strip.
- **How (typical):** Pad oxide 10 to 20 nm; LPCVD nitride 100 to 200 nm (thickness sets the CMP stop margin and the final STI step height) [Xiao; Wolf Vol. 3].
- **Watch out:** Nitride thickness non-uniformity becomes STI height non-uniformity after CMP.
- **Q&A:**
    1. *Why must the nitride be thicker for STI than the nitride used as an implant screen in B1a?* CMP removes some nitride while clearing the oxide (finite selectivity), and the nitride thickness defines how high the STI oxide stands above silicon after the strip.
    2. *What determines the nitride thickness for STI?* It must survive CMP over-polish (finite selectivity) and set the final STI step height above silicon after the nitride and pad strips.

### B8: Mask 3 STI: PR, align/expose, develop
![cross-section](../figures/B/B8.svg)
- **Mask:** Mask 3, STI (active area). Clear field: chrome over active areas; with positive resist the resist remains over the active areas and the trench regions open.
- **What happens:** Resist patterned: openings over the future trenches.
- **Why:** Defines all active areas; one of the critical masks (minimum active width and spacing set density).
- **How (typical):** DUV KrF (248 nm) for 0.25 µm and below; i-line for older generations; BARC on the nitride [Xiao; Quirk].
- **Watch out:** Corner rounding of active areas, linewidth control of narrow active lines.
- **Q&A:**
    1. *Compare the minimum isolation width possible with STI and with LOCOS.* LOCOS loses about the bird's-beak length on each side, so the isolation pitch cannot shrink much below about 1 µm. STI walls are near vertical, so isolation width equals the drawn width (down to about 0.2 µm and below).
    2. *Why is BARC important on this layer?* The nitride reflects strongly; without BARC, standing waves and swing-curve effects change the active-area CD.

### B9: Etch nitride, pad oxide, and silicon trench
![cross-section](../figures/B/B9.svg)
- **Mask:** none (resist from Mask 3).
- **What happens:** Plasma etch removes nitride and pad oxide in the openings, then etches a trench into the silicon with near-vertical, slightly tapered walls.
- **Why:** The trench, later filled with oxide, isolates neighbouring active areas.
- **How (typical):** Nitride/oxide: fluorocarbon RIE; silicon: Cl2/HBr/O2 in a high-density plasma; trench depth about 0.3 to 0.5 µm, wall angle about 75 to 85° (a small taper helps fill); top-corner rounding is important [Xiao; Plummer; Wolf Vol. 3]. Many fabs strip the resist after the nitride etch and use the nitride as hard mask for the silicon etch (as in Flow C).
- **Watch out:** Sharp top corners (gate oxide thins there, field crowds: "corner parasitic transistor", kink in Id-Vg); microtrenching at the trench bottom; depth loading between wide and narrow trenches.
- **Q&A:**
    1. *Why is a tapered trench preferred over a perfectly vertical one?* Deposited oxide fills a tapered trench without overhang or void; a vertical or re-entrant trench closes at the top first and traps a void.
    2. *What is the corner parasitic transistor in STI?* At a sharp top corner the gate field is concentrated, and the gate oxide may be thinner, so the corner turns on at a lower VT than the flat channel. It adds a hump to the subthreshold curve.

### B9a: Trench liner oxidation (implied step)
![cross-section](../figures/B/B9a.svg)
- **Mask:** none. *Implied:* not on the slides, but every STI process has it. The resist is also stripped before this step (implied).
- **What happens:** A thin thermal oxide grows on the trench walls and bottom; the nitride above the active areas prevents oxidation there. The trench corners round slightly.
- **Why:** Repairs plasma etch damage on the trench walls, rounds the top corners (less field crowding), and gives a high-quality Si/SiO2 interface along the trench (low leakage), which the CVD fill cannot.
- **How (typical):** Dry O2 (sometimes with HCl), about 1000 to 1100 °C, 10 to 30 nm [Xiao; Wolf Vol. 3]. Higher temperature rounds corners better because the oxide can flow viscously above about 960 °C.
- **Watch out:** Oxidation stress at corners (dislocations), oxidant creeping under the nitride (a small bird's beak at the trench edge).
- **Q&A:**
    1. *Why does a high-temperature liner oxidation round the corners better than a low-temperature one?* Above about 950 to 1000 °C SiO2 relaxes stress by viscous flow; at lower temperature the stress at convex corners slows oxidation there and the corner stays sharp.
    2. *Why is the liner grown before, not after, the HDP fill?* Oxidant would have to diffuse through the thick fill to reach the trench walls, oxidizing slowly and stressing the structure; before filling the walls are directly exposed.

### B10: HDP-CVD USG trench fill
![cross-section](../figures/B/B10.svg)
- **Mask:** none.
- **What happens:** Undoped oxide fills the trenches and covers the nitride. In HDP-CVD the oxide deposits mainly on horizontal surfaces and argon ions sputter the top corners at the same time, so trenches fill from the bottom up without a void.
- **Why:** The trench must be completely filled with good insulating oxide. Voids would trap slurry or chemicals later and create leakage or shorts.
- **How (typical):** HDP-CVD (inductively coupled plasma, 1 to 10 mTorr) with SiH4 + O2 + Ar, 300 to 400 °C wafer temperature, deposition-to-sputter ratio about 3 to 6; overfill about 0.5 to 1 µm; then a densification anneal at about 900 to 1100 °C [Xiao; Wolf Vol. 3]. In older flows: TEOS-O3 SACVD.
- **Watch out:** Voids in narrow trenches, plasma damage, corner clipping of the nitride, different thickness over wide and narrow regions (affects CMP).
- **Q&A:**
    1. *Why does simultaneous sputtering improve gap fill?* Sputter yield is highest at about 45° incidence, so the overhanging corners at the trench top are removed as fast as they grow; the opening stays open until the bottom has filled.
    2. *Why densify the fill oxide?* As-deposited CVD oxide has a higher wet-etch rate; densification makes it etch like thermal oxide, so later HF steps do not recess the STI too much.

### B11: CMP USG, stop on nitride
![cross-section](../figures/B/B11.svg)
- **Mask:** none.
- **What happens:** Chemical mechanical polishing removes the oxide above the nitride level. The nitride acts as polish stop; oxide remains only in the trenches, flush with the nitride.
- **Why:** Makes the surface globally flat and separates the oxide into isolated trench plugs.
- **How (typical):** Rotary polisher, silica or ceria slurry, down force a few psi; oxide:nitride selectivity about 3 to 5 with silica, above 20 to 50 with ceria-based high-selectivity slurries; endpoint by motor current or optical detection; post-CMP brush clean with dilute NH4OH and HF [Xiao; Plummer; Campbell]. Removal rate follows Preston's equation, RR = Kp·P·v.
- **Watch out:** Dishing of oxide in wide trenches; erosion of nitride in dense arrays; oxide residue on nitride in low-density areas (blocks the nitride strip); scratches; slurry particles. Dummy active-area fill and a reverse-mask etch reduce pattern dependence.
- **Q&A:**
    1. *State Preston's equation and use it: Kp = 1×10⁻¹³ Pa⁻¹, P = 30 kPa, v = 1 m/s. Removal rate?* RR = 1×10⁻¹³ × 3×10⁴ × 1 = 3×10⁻⁹ m/s = 3 nm/s = 180 nm/min.
    2. *Explain dishing and erosion.* Dishing: the soft oxide in a wide trench is polished below the surrounding nitride because the pad bends into wide areas. Erosion: in dense arrays the nitride itself thins because pressure concentrates on the narrow nitride islands.
    3. *Why was STI impossible before CMP became available?* Without global planarization the overfill oxide could not be removed evenly over trenches of all widths; etchback alone leaves large thickness differences.

### B12: Strip nitride and pad oxide, clean
![cross-section](../figures/B/B12.svg)
- **Mask:** none.
- **What happens:** Hot phosphoric acid removes the nitride; HF removes the pad oxide. The STI oxide, which was flush with the nitride top, now stands somewhat above the silicon (positive step height), and loses a little oxide in the HF.
- **Why:** Bare active silicon is needed for the next implants and the gate oxide.
- **How (typical):** H3PO4 at about 150 to 165 °C; dilute HF timed; RCA clean [Xiao].
- **Watch out:** Divots: HF over-etch at the STI edge recesses the oxide below the silicon corner, wrapping the later gate around the corner (corner device, gate-oxide thinning, poly stringers in the divot). Step-height control is therefore critical.
- **Q&A:**
    1. *Why should the STI top end slightly above the silicon after this step?* Every later HF clean (sacrificial oxide, screen oxide, pre-gate clean) recesses the STI oxide. Starting above the silicon leaves margin so that the final STI is flush, not recessed (no divot).
    2. *What sets the initial step height?* Nitride thickness minus nitride loss in CMP, minus oxide lost in the strip steps.

---

## Part 3: Threshold adjust and gate (B13 to B17)

### B13: Mask 4: N-channel VT adjust implant
![cross-section](../figures/B/B13.svg)
- **Mask:** Mask 4, N-channel VT adjust. Dark field: opening over the NMOS (P-well) region.
- **What happens:** A thin screen oxide is grown (implied), resist is patterned with Mask 4, and a shallow low-dose implant goes into the NMOS channel region.
- **Why:** Fine-tunes the NMOS threshold voltage, which the well doping alone does not set precisely.
- **How (typical):** B+ at about 10 to 30 keV or BF2+ at 30 to 60 keV, dose about 1×10¹² to 1×10¹³ cm⁻² [Xiao; Plummer; Wolf Vol. 3].
- **Watch out:** Dose errors shift VT almost linearly (ΔVT ≈ q·ΔQ/Cox for a shallow implant); boron loss into the gate oxide during oxidation.
- **Note on the slides:** the slide labels this mask and the next one both "Mask 4"; the correct numbers are Mask 4 (NMOS) and Mask 5 (PMOS). The slide also shows phosphorus implanted into the P-well region for the N-channel adjust. In the standard references the NMOS VT adjust with an n+ poly gate uses boron (p-type), because the goal is to make the channel surface more p-type and raise VT to a positive value of a few tenths of a volt. Phosphorus into the P-well would lower the NMOS VT (counter-doping). That can be done intentionally when the retrograde well leaves the surface too highly doped, but it is the less common case. Follow your lecturer for the exam, and state the reasoning: the sign of ΔVT follows the dopant type.
- **Q&A:**
    1. *A boron VT implant of 5×10¹¹ cm⁻² (fully inside the depletion region) with tox = 5 nm. Estimate ΔVT.* Cox = 3.9 × 8.85×10⁻¹⁴ / 5×10⁻⁷ = 6.9×10⁻⁷ F/cm²; ΔVT = qQ/Cox = 1.6×10⁻¹⁹ × 5×10¹¹ / 6.9×10⁻⁷ ≈ +0.12 V.
    2. *Does a boron implant into an NMOS channel raise or lower VT, and why?* Raise. Extra acceptors add negative depletion charge that the gate must balance before inversion, so more gate voltage is needed.
    3. *Does a phosphorus implant into an NMOS channel raise or lower VT?* Lower, because donors compensate the acceptors; at high dose it can make a depletion-mode (normally on) NMOS.

### B14: Mask 5: P-channel VT adjust implant
![cross-section](../figures/B/B14.svg)
- **Mask:** Mask 5, P-channel VT adjust. Dark field: opening over the PMOS (N-well) region. (The slide labels it "Mask 4"; it is the fifth mask.)
- **What happens:** Resist from B13 stripped; new resist patterned with Mask 5; a shallow implant goes into the PMOS channel region.
- **Why:** Sets the PMOS threshold voltage (negative, of similar magnitude to the NMOS VT).
- **How (typical):** Depends on the gate doping [Xiao; Plummer; Wolf Vol. 3; Sze]:
    - single n+ poly gate for both devices (most 0.8 to 0.35 µm processes): the n+ gate on an N-well gives a too negative VT, so a shallow **boron** implant makes the surface p-type and moves VT toward zero (a buried-channel PMOS); dose about 1×10¹² to 5×10¹² cm⁻²;
    - dual-poly (p+ gate for PMOS, common at 0.25 µm and below): the PMOS VT is close to the right value or slightly too small in magnitude, and an **arsenic or phosphorus** implant makes it more negative (surface channel).
- **Watch out:** The buried-channel PMOS of the n+ gate case has poor short-channel behaviour; that is one reason why processes moved to p+ poly gates for PMOS.
- **Note on the slides:** the slide shows boron into the N-well region. That matches the n+ poly-gate case above (boron makes |VT| smaller). With p+ PMOS gates the species would be As or P instead.
- **Q&A:**
    1. *A shallow boron implant into the PMOS channel: does |VT| increase or decrease?* Decrease. Acceptors compensate the N-well donors at the surface, so less negative gate voltage is needed for inversion (VT moves toward zero).
    2. *Why does an n+ poly gate give a large negative VT on an N-well?* The work-function difference φms between n+ poly and n-type silicon is small (close to zero) and the depletion charge in an n-type body is positive, so VT = VFB − 2φF − Qd/Cox becomes strongly negative. Replacing the n+ gate by a p+ gate raises φms by about 1.1 V and moves VT about 1 V toward zero.
    3. *What is a buried-channel transistor?* The channel forms slightly below the surface in the thin p-type layer created by the counter-doping implant. It has higher mobility but poorer gate control and more short-channel effects.

### B15: Gate oxidation, LPCVD polysilicon
![cross-section](../figures/B/B15.svg)
- **Mask:** none.
- **What happens:** Resist is stripped and the screen oxide removed in HF (implied). The gate oxide grows on the active silicon; the STI oxide does not grow. Then a conformal polysilicon film is deposited.
- **Why:** Gate dielectric and gate electrode. At this generation the oxide is a few nanometres, so its quality and thickness control dominate VT and reliability.
- **How (typical):**
    - Gate oxide: dry O2 (or O2 with N2O/NO for nitrided oxide in the late 1990s), 800 to 950 °C in vertical furnace or RTO; thickness about 15 nm at 0.8 µm down to about 3 to 4 nm at 0.18 µm.
    - Poly: LPCVD SiH4, 600 to 650 °C, 150 to 300 nm. Often undoped poly here, doped later by the S/D implants (dual-poly) [Xiao; Plummer; Wolf Vol. 3].
- **Watch out:** Gate-oxide thinning at STI corners and divots; boron penetration from p+ poly through thin oxide (nitrided oxide reduces it); poly grain size affecting gate CD.
- **Q&A:**
    1. *Why nitrided gate oxide in the late 1990s?* Nitrogen at the interface blocks boron diffusion from p+ poly gates into the channel and improves hot-carrier resistance.
    2. *Gate oxide 4 nm, gate area 0.25 × 10 µm. Gate capacitance?* Cox = 3.9 × 8.85×10⁻¹² / 4×10⁻⁹ = 8.6×10⁻³ F/m²; area 2.5×10⁻¹² m²; C ≈ 2.2×10⁻¹⁴ F = 22 fF.

### B16: Mask 6: gate & local interconnect
![cross-section](../figures/B/B16.svg)
- **Mask:** Mask 6, gate and local interconnect (poly). Clear field: chrome lines for gates and poly lines.
- **What happens:** Resist is coated, exposed, and developed; resist lines remain over the gates and the local poly interconnect on STI.
- **Why:** The most critical lithography layer: it sets the gate length L.
- **How (typical):** KrF DUV (248 nm) stepper/scanner with chemically amplified resist, NA about 0.5 to 0.6, BARC; often with OPC and resist trimming for sub-0.25 µm gates [Xiao; Quirk].
- **Watch out:** CD variation across field and wafer, line-end shortening at gate end caps, reflective notching over STI steps.
- **Q&A:**
    1. *Why do chemically amplified resists need a post-exposure bake?* Exposure releases a photo-acid; during PEB each acid molecule catalyses many deprotection reactions, which makes the resist soluble. Without PEB the image does not form.
    2. *What is OPC and why is it used on this mask?* Optical proximity correction: the reticle shapes are biased and decorated (serifs, hammerheads) so that dense and isolated gates and line ends print at the designed size.

### B17: Etch polysilicon (+ strip PR)
![cross-section](../figures/B/B17.svg)
- **Mask:** none (resist from Mask 6).
- **What happens:** Anisotropic plasma etch removes poly outside the resist lines, stopping on the thin gate oxide; resist is then stripped. Gates and a poly line on the STI remain.
- **Why:** Defines gate length and the local poly interconnect.
- **How (typical):** Cl2/HBr/O2 in high-density (ICP or ECR) plasma; main etch, soft landing with high selectivity poly:oxide above 100 for 3 to 5 nm gate oxide; resist strip O2 ash + SC-1/piranha [Xiao; Plummer].
- **Watch out:** Gate-oxide punch-through (pitting of S/D silicon), notching at the gate foot, stringers in STI divots, plasma charging damage.
- **Q&A:**
    1. *Gate oxide 4 nm, poly 250 nm, 30 % over-etch. What selectivity is needed to lose at most 2 nm of oxide?* Over-etch removes the equivalent of 75 nm of poly; 75/2 ≈ 38; with margin, selectivity above about 50 to 100.
    2. *Why is the poly etch done in several steps (breakthrough, main etch, over-etch)?* Breakthrough removes native oxide; the main etch is fast with endpoint; the over-etch uses a highly selective chemistry to clear residues without punching the thin gate oxide.

---

## Part 4: LDD, spacer, source/drain (B18 to B24)

### B18: Mask 7: N-channel LDD
![cross-section](../figures/B/B18.svg)
- **Mask:** Mask 7, N-channel LDD (NLDD). Dark field: opening over the NMOS region.
- **What happens:** Resist patterned to open the NMOS region and cover the PMOS region.
- **Why:** Implant mask for the NMOS lightly doped drain.
- **How (typical):** i-line or DUV; non-critical (edges on STI) [Xiao].
- **Watch out:** As for all select masks: the edge must land on STI.
- **Q&A:**
    1. *Why is this mask reused in B23?* The N+ source/drain implant needs exactly the same open region (all NMOS active areas plus N-well taps in a full layout); see B23.
    2. *Does this mask need tight overlay?* No; the implant window edge lands on STI, and the gate defines the LDD edge, so overlay of a few hundred nm is acceptable.

### B19: N-channel LDD implantation (arsenic)
![cross-section](../figures/B/B19.svg)
- **Mask:** none (resist from Mask 7; gate self-aligns).
- **What happens:** A low-dose, low-energy arsenic implant forms shallow n- regions next to the NMOS gate.
- **Why:** The LDD lowers the peak electric field at the drain end of the channel. This reduces hot-carrier injection into the gate oxide (VT drift and transconductance loss over the lifetime), the main reliability problem of short NMOS devices at 5 V and 3.3 V.
- **How (typical):** As+ (or P+ in early LDDs) about 1×10¹³ to 1×10¹⁴ cm⁻², 10 to 40 keV; in late 1990s, higher-dose shallow "extensions" (about 10¹⁴ to 10¹⁵ cm⁻²) took over [Xiao; Plummer; Wolf Vol. 3; Sze].
- **Watch out:** Too lightly doped LDD adds series resistance (lower drive current); too heavily doped loses the field reduction.
- **Q&A:**
    1. *What is hot-carrier degradation?* Electrons accelerated by the high lateral field near the drain gain enough energy to cross the Si/SiO2 barrier (about 3.1 eV) or create interface traps. Trapped charge shifts VT and lowers mobility over time.
    2. *Why is LDD less critical for PMOS?* Holes have a lower impact-ionization rate and a higher barrier to the oxide (about 4.8 eV), so PMOS hot-carrier degradation is smaller.

### B20: Mask 8: P-channel LDD
![cross-section](../figures/B/B20.svg)
- **Mask:** Mask 8, P-channel LDD (PLDD). Dark field: opening over the PMOS region.
- **What happens:** Resist from B19 stripped; new resist opens the PMOS region.
- **Why:** Implant mask for the PMOS LDD.
- **How (typical):** As B18 [Xiao].
- **Watch out:** As B18.
- **Q&A:**
    1. *If PMOS hot-carrier effects are small, why is a PMOS LDD still implanted?* To control short-channel effects with a shallow extension next to the gate and to keep the deep p+ junction away from the channel, so the structure of both devices stays symmetric with the spacer.
    2. *Which region does the resist protect in this loop?* The NMOS (P-well) region, so the BF2 LDD does not counter-dope the NMOS n- LDD.

### B21: P-channel LDD implantation (BF2+)
![cross-section](../figures/B/B21.svg)
- **Mask:** none (resist from Mask 8; gate self-aligns).
- **What happens:** BF2+ ions form shallow p- regions next to the PMOS gate.
- **Why:** Shallow PMOS extension; controls short-channel effects.
- **How (typical):** BF2+ 20 to 50 keV (boron energy only 11/49 of that), about 1×10¹³ to 1×10¹⁴ cm⁻² (higher for extensions) [Xiao; Plummer].
- **Watch out:** Fluorine can enhance boron penetration through thin gate oxide; boron transient enhanced diffusion deepens the junction.
- **Q&A:**
    1. *Why use BF2+ instead of B+ for shallow p-type junctions?* For a given implanter energy, the boron atom gets only 22 % of the energy, giving a much shallower profile; the heavy molecule also amorphizes the surface, reducing channeling.
    2. *Why is a PMOS LDD shallower than the deep p+ S/D?* It must keep the junction near the gate shallow to control short-channel effects, while the deep S/D far from the gate gives low resistance and room for silicide.

### B22: Sidewall spacer: USG deposition + anisotropic etchback
![cross-section](../figures/B/B22.svg)
- **Mask:** none.
- **What happens:** Resist from B21 is stripped. A conformal CVD oxide covers the gates. A blanket anisotropic etch removes the oxide thickness from all flat surfaces; on the gate sidewalls the vertical thickness is much larger, so oxide "spacers" remain. The thin gate oxide on the source/drain is removed at the same time.
- **Why:** The spacers offset the following heavy S/D implants from the gate edge, so the n- / p- LDD remains under the spacer, and they separate gate from S/D during salicidation (prevents silicide bridging).
- **How (typical):** LPCVD or PECVD TEOS oxide (sometimes nitride or oxide/nitride stack), 100 to 200 nm; RIE CF4/CHF3/Ar, end-point on silicon; spacer width roughly equal to the deposited thickness [Xiao; Plummer].
- **Watch out:** Spacer width variation directly changes LDD length and series resistance; over-etch recesses the STI oxide and damages S/D silicon; residual oxide on S/D blocks silicide.
- **Q&A:**
    1. *Why does a blanket anisotropic etch leave material only on sidewalls?* Directional ions remove material vertically at the same rate everywhere. Next to a step, the film measured vertically is as thick as the step height plus the film, so after removing one film thickness, material remains beside the step.
    2. *Gate height 250 nm, oxide deposited 150 nm. Approximate spacer width at the bottom?* About equal to the deposited thickness, ≈ 150 nm (slightly less with over-etch).

### B23: N-channel source/drain implantation
![cross-section](../figures/B/B23.svg)
- **Mask:** **Mask 7 (NLDD) reused.** The slide gives no mask number. A mask is required, because the NMOS S/D implant must not reach the PMOS. The open region is the same as for the NLDD implant, so fabs reuse the Mask 7 reticle for a second lithography loop. If a separate N+ select reticle were used, the flow would have 19 masks instead of 18.
- **What happens:** New resist is patterned (Mask 7 again); a high-dose arsenic implant forms deep n+ source/drain regions outside the spacers. The poly gate is doped n+ too.
- **Why:** Low-resistance source and drain for contacts; n+ doping of the NMOS gate.
- **How (typical):** As+ 2×10¹⁵ to 5×10¹⁵ cm⁻², 30 to 60 keV [Xiao; Plummer].
- **Watch out:** Amorphization and end-of-range defects; channeling; resist hardening (difficult strip).
- **Q&A:**
    1. *Why can the NLDD mask be reused for the N+ S/D implant?* Both implants go into the same NMOS regions and are blocked from the same PMOS regions. The spacers, not the resist, set the different lateral positions.
    2. *Count the masks of Flow B if separate N+ and P+ select reticles were used instead of reusing Mask 7.* 19.

### B24: Mask 9: P-channel source/drain, boron implantation (+ S/D anneal)
![cross-section](../figures/B/B24.svg)
- **Mask:** Mask 9, P-channel source/drain (P+ select). Dark field: opening over the PMOS region. (Some flows reuse the PLDD mask here in the same way as B23.)
- **What happens:** Resist patterned; boron (or BF2) forms deep p+ source/drain outside the spacers and dopes the PMOS gate p+. Resist stripped. A rapid thermal anneal (*implied* on the slide) activates all S/D implants.
- **Why:** Low-resistance PMOS source/drain and p+ PMOS gate (dual-poly).
- **How (typical):** B+ 2 to 10 keV or BF2+ 15 to 40 keV, 2×10¹⁵ to 5×10¹⁵ cm⁻²; RTA 1000 to 1050 °C, 10 to 30 s in N2 [Xiao; Plummer].
- **Watch out:** Boron penetration through the gate oxide into the channel (VT shift); transient enhanced diffusion; dopant cross-diffusion between n+ and p+ poly in a shared gate line.
- **Q&A:**
    1. *Why RTA instead of a furnace anneal here?* It activates dopants at high temperature for seconds, giving high activation with little diffusion, so junctions stay shallow.
    2. *What is transient enhanced diffusion (TED)?* Implant damage releases excess silicon interstitials during the first seconds of anneal; boron diffuses with interstitials, so its diffusivity is temporarily enhanced by orders of magnitude.

---

## Part 5: Salicide and contacts (B25 to B29)

### B25: Titanium salicide
![cross-section](../figures/B/B25.svg)
- **Mask:** none (self-aligned: "salicide" = self-aligned silicide).
- **What happens:** One figure shows the result of five sub-steps:
    1. Ar+ sputter clean removes native oxide from silicon and poly surfaces;
    2. Ti is sputtered over the whole wafer;
    3. RTP anneal 1 in N2: Ti reacts with Si where it touches silicon (S/D and gate tops) and forms the high-resistivity C49 TiSi2 phase; on oxide (spacers, STI) Ti does not react; the top surface of the Ti turns to TiN in the N2;
    4. selective wet strip removes unreacted Ti and TiN from the oxide, leaving silicide only on silicon;
    5. RTP anneal 2 at higher temperature converts C49 to the low-resistivity C54 TiSi2 phase.
- **Why:** Silicide lowers the sheet resistance of S/D and gate from roughly 50 to 100 Ω/sq to about 2 to 5 Ω/sq and gives low contact resistance. Without it, the series resistance of the narrow S/D regions and long poly gates would limit speed at 0.35 µm and below.
- **How (typical):** Ti 20 to 50 nm (PVD); RTP 1 at about 650 to 700 °C, 20 to 60 s in N2 (C49, about 60 to 70 µΩ·cm); strip in SC-1 (NH4OH : H2O2 : H2O) or H2SO4/H2O2; RTP 2 at about 800 to 900 °C, 10 to 30 s (C54, about 13 to 20 µΩ·cm). About 2.27 nm Si is consumed per nm Ti, and TiSi2 is about 2.5 × the Ti thickness [Xiao; Plummer; Wolf Vol. 3; Campbell].
- **Watch out:**
    - Bridging: if anneal 1 is too hot, Si diffuses over the spacer and silicide forms on it, shorting gate to S/D. That is why the first anneal is kept low and the strip comes before the high-temperature anneal.
    - Narrow-line effect: on lines below about 0.25 µm the C49 to C54 transformation lacks nucleation sites and the line stays high resistance; this pushed the industry to CoSi2 (Flow C).
    - Junction leakage if silicide consumes too much of a shallow junction; agglomeration at high temperature.
- **Q&A:**
    1. *Why two anneals instead of one high-temperature anneal?* A single high-temperature anneal would let silicon diffuse along the spacer and form silicide there (bridging). The low-temperature first anneal forms silicide only on silicon; after the unreacted Ti is stripped, the second anneal can be hot safely.
    2. *Ti 30 nm reacts fully. How much silicon is consumed and how thick is the TiSi2?* Si consumed ≈ 2.27 × 30 = 68 nm; TiSi2 ≈ 2.5 × 30 = 75 nm. The S/D junction must be deeper than about 70 nm plus margin.
    3. *Sheet resistance of 75 nm C54 TiSi2 with ρ = 15 µΩ·cm?* Rs = 15×10⁻⁶ / 7.5×10⁻⁶ = 2 Ω/sq.
    4. *Why the name "salicide"?* Self-aligned silicide: the silicide forms only where metal meets silicon, so no mask is needed; the spacers and STI define the pattern.

### B26: PMD: barrier nitride, BPSG deposition and reflow
![cross-section](../figures/B/B26.svg)
- **Mask:** none.
- **What happens:** A thin nitride is deposited over the silicided transistors, then BPSG, which is reflowed to smooth the surface. Together they form the pre-metal dielectric (PMD).
- **Why:** The nitride blocks B/P diffusion from BPSG into the devices and acts as the contact-etch stop. BPSG insulates poly from Metal 1, getters mobile ions, and is smoothed by reflow; it must reflow at a temperature the TiSi2 survives.
- **How (typical):** PECVD or LPCVD nitride 20 to 50 nm; SACVD/APCVD BPSG 0.5 to 1 µm (B and P each a few wt%); reflow 800 to 900 °C furnace or RTP 900 to 1000 °C for tens of seconds [Xiao; Wolf Vol. 3]. In late 1990s flows the PMD is often planarized by CMP after reflow; in the drawing the W CMP of B29 ends on a nearly flat BPSG.
- **Watch out:** Silicide agglomeration if reflow is too hot; voids between closely spaced gates; moisture uptake in high-P BPSG.
- **Q&A:**
    1. *Why must the reflow budget be lower here than in Flow A?* TiSi2 degrades (agglomerates) above about 900 °C for long times, and shallow junctions must not move.
    2. *What role does the nitride play in the contact etch?* The oxide etch stops on it everywhere, even where the BPSG is thick or thin, and a short, separate nitride etch then opens all contacts evenly without over-etching the silicide.

### B27: Mask 10: contact hole
![cross-section](../figures/B/B27.svg)
- **Mask:** Mask 10, contact. Dark field: small clear squares at each contact.
- **What happens:** Resist coated, exposed, developed; small openings over each contact location on the silicided S/D.
- **Why:** Defines where W plugs connect Metal 1 to S/D (and to gates, out of this plane).
- **How (typical):** DUV, contact size about 0.25 to 0.5 µm; one of the critical masks (overlay to gate) [Xiao; Quirk].
- **Watch out:** Overlay error: a contact overlapping the gate or STI edge.
- **Q&A:**
    1. *What does the nitride etch stop allow in the layout?* "Borderless" contacts: a contact may overlap the STI edge or the spacer, because the etch stops on nitride and does not dig into STI oxide beside the junction.
    2. *Why is the contact mask among the critical layers?* Contact size and overlay to the gate are tight: misalignment shorts contact to gate or lands it on STI, and small holes need precise dose and focus.

### B28: Contact etch (BPSG etch)
![cross-section](../figures/B/B28.svg)
- **Mask:** none (resist from Mask 10).
- **What happens:** Anisotropic oxide etch through BPSG stops on the nitride; a short nitride etch then opens to the TiSi2. Holes have near-vertical walls.
- **Why:** Open contact holes for W plugs. Vertical walls and small size are possible because W CVD fills them; no wine-glass taper is needed (contrast A50).
- **How (typical):** High-density or MERIE plasma, C4F8/CO/Ar or CHF3/CF4/Ar; oxide:nitride selectivity about 10 to 20; then CHF3/O2 nitride etch [Xiao; Plummer].
- **Watch out:** Etch stop in high-aspect-ratio holes (polymer build-up), different depth over gate and S/D, silicide attack in over-etch.
- **Q&A:**
    1. *Why do tall narrow contacts suffer from "etch stop"?* Fluorocarbon polymer deposits faster than ions can clear it at the bottom of a deep hole; the etch stalls before reaching the stop layer.
    2. *How does the nitride etch-stop layer make contact depth differences harmless?* Holes over thick BPSG and over thin BPSG all stop on nitride; the short nitride etch then opens them all evenly.

### B29: Ti/TiN deposition, W CVD, W CMP (W plugs)
![cross-section](../figures/B/B29.svg)
- **Mask:** none.
- **What happens:** Resist is stripped (implied). A thin Ti then TiN layer lines the holes, CVD tungsten fills them completely, and CMP removes W and Ti/TiN from the top surface, leaving W plugs flush with the BPSG.
- **Why:**
    - Ti: getters residual oxide, lowers contact resistance, and improves adhesion ("glue").
    - TiN: barrier: blocks the WF6 and fluorine of the W CVD from attacking Ti and silicon, and W does not nucleate well on oxide.
    - W: fills high-aspect-ratio holes conformally, which sputtered Al cannot.
    - CMP: removes the blanket W and leaves a flat surface for Metal 1.
- **How (typical):** Ti 10 to 30 nm and TiN 20 to 50 nm by PVD (collimated or ionized) or TiN by MOCVD; W CVD: nucleation WF6 + SiH4, then bulk WF6 + H2 at about 400 to 475 °C, 30 to 90 Torr; W CMP with alumina or silica slurry plus oxidizer (H2O2, ferric nitrate, or iodate) [Xiao; Plummer; Wolf Vol. 2].
- **Watch out:** Keyhole seam in the plug centre; volcanoes (WF6 attacks Ti through weak TiN and blows up the film); plug recess or protrusion after CMP; W residues on the oxide (shorts between plugs).
- **Q&A:**
    1. *Why must the hole be lined with TiN before W CVD?* WF6 reacts violently with Ti and with Si (Ti fluoride formation, "volcanoes", silicon encroachment); TiN blocks it and gives a nucleation surface for W.
    2. *A 0.35 µm hole is to be filled by conformal W. Minimum W thickness on the flat?* Half the hole width after the liner: about (0.35 − 2 × 0.05)/2 ≈ 0.13 µm; in practice 0.3 to 0.5 µm is deposited to ensure full closure.
    3. *Why tungsten and not copper for contacts in this era?* Cu diffuses into silicon and kills devices; W is stable on TiN/TiSi2, fills conformally by CVD, and its higher resistivity matters little in short plugs.

---

## Part 6: Metal 1 to Metal 4 (B30 to B50)

### B30: Al-Cu alloy deposition, TiN ARC
![cross-section](../figures/B/B30.svg)
- **Mask:** none.
- **What happens:** A metal stack is sputtered: a thin Ti/TiN underlayer, Al-Cu alloy, and a thin TiN on top as anti-reflective coating (ARC).
- **Why:** Metal 1 wiring. Cu improves electromigration; the Ti underlayer forms TiAl3 that shunts voids and improves texture; the TiN ARC suppresses reflections in lithography and is the via-etch stop.
- **How (typical):** DC magnetron PVD in a cluster tool without vacuum break; Ti 10 to 30 nm / TiN 20 to 40 nm / Al-0.5 % Cu 0.4 to 0.8 µm (Cu 0.5 to 2 %) / TiN ARC 25 to 50 nm; deposition at 200 to 300 °C [Xiao; Wolf Vol. 2; Plummer]. No Si is added to the Al any more, because Al never touches silicon (W plugs and TiN barrier in between).
- **Watch out:** Hillocks, grain size, Cu precipitates (Al2Cu) causing etch residue, ARC thickness control.
- **Q&A:**
    1. *Why does Al-Cu here contain no Si, unlike Flow A?* Silicon was added to stop Al from dissolving Si at contacts (spiking). With W plugs and TiN barriers, aluminium never touches silicon.
    2. *Why is the ARC TiN instead of an organic coating?* It stays in the final stack as part of the conductor, survives the metal etch, and serves as via-etch stop; no extra strip is needed.

### B31: Mask 11: Metal 1
![cross-section](../figures/B/B31.svg)
- **Mask:** Mask 11, Metal 1. Clear field: chrome lines.
- **What happens:** Resist lines are patterned over the future Metal 1 lines.
- **Why:** Defines the first wiring level (densest level).
- **How (typical):** DUV for 0.25 µm; resist about 0.6 to 1 µm [Xiao].
- **Watch out:** Overlay to W plugs: a plug left uncovered gets etched during metal over-etch (W does not etch in Cl2 but its liner can be attacked; partial coverage raises resistance).
- **Q&A:**
    1. *Why must every plug be fully covered by metal (enclosure)?* Uncovered parts of the plug are exposed to the metal etch and later to the IMD process; contact resistance and reliability degrade.
    2. *Why is a TiN ARC under the resist needed on this layer?* Al-Cu reflects about 90 % of UV; TiN absorbs it and prevents reflective notching and CD variation over steps.

### B32: Metal etch
![cross-section](../figures/B/B32.svg)
- **Mask:** none (resist from Mask 11).
- **What happens:** The TiN/Al-Cu/Ti/TiN stack between lines is etched anisotropically, stopping on BPSG; resist is stripped (shown after strip).
- **Why:** Separates the Metal 1 lines.
- **How (typical):** Cl2/BCl3 (+ N2 or CHF3) in high-density plasma; post-etch passivation (H2O vapour or CF4/O2 plasma) against corrosion; strip by O2 ash + amine-based solvent [Xiao; Plummer].
- **Watch out:** Corrosion from residual Cl, Cu-rich residues, notching, resist poisoning of fine lines; piranha must not be used.
- **Q&A:**
    1. *Name a resist strip method that is safe on Al-Cu and one that is not.* Safe: O2 (or H2O/O2) plasma ash followed by an organic, Al-compatible stripper. Not safe: piranha or SC-1, which dissolve Al.
    2. *Why is a post-etch passivation needed after Cl2/BCl3 metal etch?* Chlorine residues in the resist and sidewall polymer react with moisture to form HCl that corrodes Al-Cu; a CF4/O2 or H2O plasma replaces Cl with F or oxide.

### B33: IMD1: PE-TEOS USG dep/etch/dep/CMP
![cross-section](../figures/B/B33.svg)
- **Mask:** none.
- **What happens:** Inter-metal dielectric 1 in four sub-steps: a first PE-TEOS oxide layer covers the lines; an argon sputter etch removes the overhanging oxide at the top corners of the gaps (opens a V-shape); a second, thicker PE-TEOS oxide fills the gaps; CMP planarizes the surface.
- **Why:** IMD isolates Metal 1 from Metal 2. Dep-etch-dep fills narrow gaps without voids; CMP gives a flat surface for via and metal lithography (depth of focus is only a few hundred nm with DUV).
- **How (typical):** PECVD TEOS + O2 at 350 to 400 °C (below the Al limit of about 450 °C); first dep about 0.2 to 0.4 µm, Ar sputter etch about 0.1 to 0.2 µm, second dep about 1 to 1.5 µm; oxide CMP removes about 0.5 µm [Xiao; Plummer; Wolf]. Late-1990s fabs replaced dep-etch-dep by HDP-CVD (simultaneous dep/sputter) and introduced FSG (k ≈ 3.5).
- **Watch out:** Keyhole voids in narrow gaps, plasma damage to devices (antenna effect), CMP thickness non-uniformity over dense versus sparse metal.
- **Q&A:**
    1. *Explain why a single conformal PECVD deposition leaves a void between close lines.* PECVD deposits faster at the top corners (larger solid angle of incoming species), forming overhangs that meet before the gap bottom is filled.
    2. *How does the sputter etch help?* Ar ions sputter fastest at about 45° facets, so the overhang corners are cut back, widening the gap opening for the second deposition.
    3. *Why PE-TEOS instead of thermal oxide or BPSG reflow here?* Aluminium limits the temperature to about 450 °C; PECVD works at 350 to 400 °C. Reflow is impossible at that temperature.

### B34: Mask 12: Via 1
![cross-section](../figures/B/B34.svg)
- **Mask:** Mask 12, Via 1. Dark field.
- **What happens:** Resist patterned with openings over Metal 1 where Via 1 lands.
- **Why:** Defines the vertical connections between Metal 1 and Metal 2.
- **How (typical):** DUV; via size about 0.3 to 0.5 µm [Xiao].
- **Watch out:** Overlay to Metal 1 (unlanded vias etch beside the line into the IMD below).
- **Q&A:**
    1. *What is an unlanded via, and what happens if it is etched too long?* A via partly beside the line below. The etch continues into the IMD beside the line, making a deep narrow slot that W may not fill and that reduces spacing to neighbours.
    2. *Which layer does the Via 1 mask align to?* Metal 1 (the lines the vias must land on), using alignment marks printed on the Metal 1 layer.

### B35: Via etch
![cross-section](../figures/B/B35.svg)
- **Mask:** none (resist from Mask 12).
- **What happens:** Anisotropic oxide etch through IMD1 stops on the TiN ARC of Metal 1; resist stripped (shown after strip).
- **Why:** Opens the vias for W plugs.
- **How (typical):** Fluorocarbon plasma as for contacts; selectivity to TiN; O2 ash + solvent strip, no wet acids [Xiao].
- **Watch out:** Via poisoning (outgassing from the dielectric prevents good metal fill), polymer residues, etching through the ARC into Al (AlF3 formation, high via resistance).
- **Q&A:**
    1. *Why is a fluorine etch through the TiN into Al harmful?* AlF3 forms on the exposed Al; it is non-volatile and insulating, giving high via resistance.
    2. *Why does the via etch stop on the TiN ARC?* The fluorocarbon oxide etch has good selectivity to TiN; stopping there protects the Al from fluorination (AlF3) and keeps via resistance low.

### B36: W deposition/CMP, Al-Cu deposition (Metal 2)
![cross-section](../figures/B/B36.svg)
- **Mask:** none.
- **What happens:** As in B29 and B30: Ti/TiN liner and W fill the vias, W CMP leaves plugs flush with IMD1; then the Ti/TiN / Al-Cu / TiN ARC stack for Metal 2 is sputtered.
- **Why:** Via 1 plugs and the Metal 2 film.
- **How (typical):** As B29 and B30; W CVD at about 400 to 450 °C is compatible with Al below [Xiao].
- **Watch out:** W CVD temperature close to the Al limit (hillocks in Metal 1), W CMP erosion of the soft PE-TEOS.
- **Q&A:**
    1. *What is specific about W CMP on a via level compared with the contact level?* The layer below is now Al (soft, temperature-sensitive) instead of silicide; the plug sits on TiN ARC, and over-polishing erodes the PE-TEOS IMD.
    2. *Why is the W liner (Ti/TiN) still needed when the via lands on TiN ARC?* Ti/TiN on the via sidewalls is the glue and the nucleation surface for W CVD; W does not nucleate well on oxide.

### B37: Mask 13: Metal 2
![cross-section](../figures/B/B37.svg)
- **Mask:** Mask 13, Metal 2. Clear field.
- **What happens:** Resist lines patterned over Metal 2 lines.
- **Why:** Metal 2 routing (often perpendicular to Metal 1 in real layouts).
- **How (typical):** As B31 [Xiao].
- **Watch out:** As B31.
- **Q&A:**
    1. *Why do adjacent metal levels usually route in perpendicular directions?* It minimizes overlap capacitance between levels and makes routing grids regular.
    2. *What is different about Metal 2 lithography compared with Metal 1?* Little: the surface is equally flat thanks to IMD CMP; that flatness is exactly why CMP was introduced.

### B38: Etch Metal 2
![cross-section](../figures/B/B38.svg)
- **Mask:** none (resist from Mask 13).
- **What happens:** Metal 2 stack etched, stopping on IMD1; resist stripped.
- **Why:** Separates Metal 2 lines.
- **How (typical):** As B32 [Xiao].
- **Watch out:** As B32.
- **Q&A:**
    1. *Metal etch stops on oxide. Why can over-etch still be a problem at upper levels?* Over-etch recesses the IMD between lines and exposes W plug tops that are not covered (misaligned), increasing topography for the next IMD fill.
    2. *Why must the Metal 2 etch avoid attacking the W plugs in Via 1?* Uncovered plug tops would be exposed to the etch and to the IMD process, raising via resistance; enclosure rules keep plugs covered by metal.

### B39: IMD2: USG dep/etch/dep/CMP
![cross-section](../figures/B/B39.svg)
- **Mask:** none.
- **What happens:** As B33, over Metal 2.
- **Why:** Isolates Metal 2 from Metal 3 and planarizes.
- **How (typical):** As B33 [Xiao].
- **Watch out:** As B33; the thermal budget of each IMD adds to the stress on the metal below (stress voiding).
- **Q&A:**
    1. *What is stress migration (stress voiding)?* Tensile stress in confined Al lines (from thermal-expansion mismatch with the oxide) drives vacancy diffusion; voids form at grain boundaries even without current.
    2. *How many CMP steps has Flow B used so far after this one?* STI (B11), W contact (B29), IMD1 (B33), W Via 1 (B36), IMD2 (B39): five.

### B40: Mask 14: Via 2
![cross-section](../figures/B/B40.svg)
- **Mask:** Mask 14, Via 2. Dark field.
- **What happens:** Resist openings over Metal 2 where Via 2 lands.
- **Why:** Connections Metal 2 to Metal 3.
- **How (typical):** As B34 [Xiao].
- **Watch out:** As B34.
- **Q&A:**
    1. *Stacked vias (Via 2 directly above Via 1) are drawn here. Why were they often forbidden in Al/W processes?* The W plug top may be recessed or dished after CMP; landing another via exactly on it gives poor contact and stress concentration. Design rules often required an offset.
    2. *Why do upper-level vias often use the same size as Via 1 in this flow?* Same W plug process and design rules; only the top via (Via 3) is enlarged for Al fill.

### B41: Via 2 etch
![cross-section](../figures/B/B41.svg)
- **Mask:** none (resist from Mask 14).
- **What happens:** Via 2 holes etched to the Metal 2 ARC; resist stripped.
- **Why:** Open Via 2.
- **How (typical):** As B35 [Xiao].
- **Watch out:** As B35.
- **Q&A:**
    1. *Why do via resistance test chains (thousands of vias in series) matter?* One bad via in millions opens a circuit; the chain measures the average and detects rare failures statistically.
    2. *What causes via-to-via resistance variation in a chain test?* Residues at the via bottom, varying via size, incomplete TiN removal, voids in W plugs, or AlF3 formation.

### B42: W plug, Metal 3 deposition
![cross-section](../figures/B/B42.svg)
- **Mask:** none.
- **What happens:** Ti/TiN + W fill Via 2, W CMP, then the Metal 3 stack is sputtered.
- **Why:** Via 2 plugs and Metal 3 film.
- **How (typical):** As B36 [Xiao].
- **Watch out:** As B36.
- **Q&A:**
    1. *Resistance of one W plug: diameter 0.4 µm, height 0.8 µm, ρ(W) = 10 µΩ·cm. Estimate.* R = ρL/A = 10×10⁻⁸ Ω·m × 0.8×10⁻⁶ / (π × (0.2×10⁻⁶)²) ≈ 0.64 Ω (liner adds more).
    2. *Why is the Metal 3 stack the same as Metal 1 and Metal 2?* Same function and process modules; reuse of qualified recipes reduces cost and risk.

### B43: Mask 15: Metal 3
![cross-section](../figures/B/B43.svg)
- **Mask:** Mask 15, Metal 3. Clear field.
- **What happens:** Resist patterned for Metal 3.
- **Why:** Metal 3 routing (semi-global).
- **How (typical):** As B31; upper levels often have larger pitch [Xiao].
- **Watch out:** As B31.
- **Q&A:**
    1. *Why do upper metal levels often have wider lines and pitch?* They carry longer global signals, clocks, and power; wider, thicker lines have lower resistance and RC delay over long distances.
    2. *Why can upper metal masks use older exposure tools?* Larger pitch and relaxed CD requirements allow i-line or older DUV tools (mix-and-match lithography), saving cost.

### B44: Metal etch, PR strip, metal anneal
![cross-section](../figures/B/B44.svg)
- **Mask:** none (resist from Mask 15).
- **What happens:** Metal 3 etched, resist stripped, then a low-temperature anneal.
- **Why:** The anneal (forming gas, about 400 to 450 °C) relaxes stress in the Al lines, lowers via resistance, and passivates interface traps in the transistors with hydrogen.
- **How (typical):** As B32; anneal 400 to 450 °C, 20 to 60 min in N2/H2 [Xiao].
- **Watch out:** Hillocks during anneal (they can pierce the next IMD and short levels).
- **Q&A:**
    1. *Why is the anneal limited to about 450 °C?* Al-Cu forms hillocks and the Al/TiN/W stack degrades above it; at about 577 °C Al-Si eutectic melting would occur if Al met Si.
    2. *Why is the anneal done after Metal 3 rather than only at the end?* It relaxes stress and lowers via resistance step by step; one anneal at the end may also be used. Fabs choose based on hillock and stress-void data.

### B45: IMD3: PE-TEOS USG dep/etch/dep/CMP
![cross-section](../figures/B/B45.svg)
- **Mask:** none.
- **What happens:** As B33, over Metal 3.
- **Why:** Isolates Metal 3 from Metal 4.
- **How (typical):** As B33 [Xiao].
- **Watch out:** As B33.
- **Q&A:**
    1. *IMD 1 µm, k = 4.0, two 1 mm long lines 0.5 µm apart, 0.5 µm thick. Estimate the coupling capacitance.* C ≈ ε·A/d = 4 × 8.85×10⁻¹² × (0.5×10⁻⁶ × 1×10⁻³) / 0.5×10⁻⁶ ≈ 35 fF (parallel-plate estimate; fringing adds more).
    2. *Why is the IMD3 surface critical even though Metal 4 is the last level?* Metal 4 lithography and the Al via fill still need a flat surface; topography would also concentrate stress in the passivation.

### B46: Mask 16: Via 3
![cross-section](../figures/B/B46.svg)
- **Mask:** Mask 16, Via 3. Dark field.
- **What happens:** Resist openings over Metal 3 for Via 3. The vias are drawn larger than Via 1/Via 2.
- **Why:** Connections to the top metal.
- **How (typical):** As B34; larger via for Al fill [Xiao].
- **Watch out:** As B34.
- **Q&A:**
    1. *Why are top-level vias drawn larger?* The top metal is thicker and carries more current; a larger, lower-aspect-ratio via can be filled directly with Al (B48).
    2. *Why is the Via 3 window larger than Via 1?* To give a low aspect ratio that sputtered or hot Al can fill directly (B48).

### B47: Via 3 etch, PR strip
![cross-section](../figures/B/B47.svg)
- **Mask:** none (resist from Mask 16).
- **What happens:** Via 3 etched through IMD3 to the Metal 3 ARC; resist stripped.
- **Why:** Open Via 3.
- **How (typical):** As B35 [Xiao].
- **Watch out:** As B35.
- **Q&A:**
    1. *Via 3 is 0.8 µm wide and 0.8 µm deep. Aspect ratio?* 1.0, compared with about 2 for a 0.4 µm Via 1 in 0.8 µm IMD.
    2. *Why is the via etch followed by a degas before metal deposition?* Moisture absorbed by the oxide during cleans outgasses during PVD and degrades adhesion and fill; a degas bake drives it out first.

### B48: Metal 4 deposition (Ti/TiN + Al-Cu filling the via directly, with no W plug)
![cross-section](../figures/B/B48.svg)
- **Mask:** none.
- **What happens:** Ti/TiN liner and a thick Al-Cu film are sputtered; the aluminium fills Via 3 directly (a small dimple remains above each via); TiN ARC on top.
- **Why the top level can skip the W plug:**
    - Via 3 is large and its aspect ratio is about 1 or less, so sputtered Al (especially hot Al or Al reflow at about 400 to 500 °C, or with ionized PVD) fills it;
    - there is no metal level above whose lithography would suffer from the dimple, and the passivation tolerates it;
    - one fewer W CVD + CMP sequence saves cost and time;
    - Al-filled vias have lower resistance than W plugs and no W/Al interface (better electromigration).
- **How (typical):** Ti 10 to 30 nm, TiN 20 to 50 nm; Al-Cu 0.8 to 1.2 µm (top metal is thicker), hot sputter or cold/hot two-step with reflow [Xiao; Wolf Vol. 2].
- **Watch out:** Incomplete fill (voids at the via bottom), poor step coverage on via sidewalls, high deposition temperature affecting lower Al levels.
- **Q&A:**
    1. *Give two reasons why Al fill is acceptable for Via 3 but not for Via 1.* Via 3 has a low aspect ratio (larger size), so sputtered Al can fill it; and the dimple on top does not matter because no fine lithography level follows.
    2. *What is "Al reflow" (hot Al) filling?* Al is deposited cold to form a continuous seed, then hot (about 400 to 500 °C) so that surface diffusion pulls Al into the via.

### B49: Mask 17: Metal 4
![cross-section](../figures/B/B49.svg)
- **Mask:** Mask 17, Metal 4. Clear field.
- **What happens:** Resist patterned for the top metal lines and the bond pad.
- **Why:** Global wiring, power distribution, bond pads.
- **How (typical):** i-line or DUV; relaxed pitch [Xiao].
- **Watch out:** Thick resist on thick metal; resist must cover the dimples.
- **Q&A:**
    1. *Why is the top metal used for power distribution?* It is the thickest and widest level, with the lowest resistance, so IR drop and electromigration are smallest there.
    2. *Why can the Metal 4 resist be thicker than the lower metal resists?* The top metal is thick and its lines are wide; thicker resist survives the long Al etch, and resolution is not critical.

### B50: Etch Metal 4
![cross-section](../figures/B/B50.svg)
- **Mask:** none (resist from Mask 17).
- **What happens:** Metal 4 stack etched; resist stripped. VSS, output, and the pad (on VDD) lines remain on IMD3.
- **Why:** Separates top-level lines.
- **How (typical):** As B32 with longer etch for thick Al [Xiao].
- **Watch out:** Residues between widely spaced thick lines; resist erosion during the long etch.
- **Q&A:**
    1. *A line 1 µm thick, 2 µm wide carries 2 mA. Current density?* J = 2×10⁻³ / (2×10⁻⁴ cm × 1×10⁻⁴ cm) = 1×10⁵ A/cm², around the usual Al-Cu design limit (about 10⁵ to 10⁶ A/cm² depending on temperature and rules).
    2. *Why is the top metal etch longer than Metal 1?* The Al-Cu is thicker (0.8 to 1.2 µm) and wide spaces must be fully cleared to avoid residues and shorts.

---

## Part 7: Passivation and pad (B51 to B54)

### B51: Passivation: USG (passivation 1) + silicon nitride (passivation 2)
![cross-section](../figures/B/B51.svg)
- **Mask:** none.
- **What happens:** A PECVD oxide (USG) and then a PECVD nitride cover the top metal.
- **Why:** As in Flow A: USG is a stress buffer, nitride blocks moisture and mobile ions and protects mechanically.
- **How (typical):** PECVD USG (or PSG) 0.2 to 0.5 µm; PECVD nitride 0.5 to 1 µm; 350 to 400 °C [Xiao; Quirk].
- **Watch out:** Nitride cracking over thick metal corners; incomplete gap fill between top lines (voids are tolerated at this level if the nitride seals).
- **Q&A:**
    1. *Why can PECVD nitride be used here but LPCVD nitride cannot?* LPCVD needs 700 to 800 °C; aluminium and the lower levels allow only about 400 to 450 °C.
    2. *Why is the nitride the top layer and not the oxide?* Nitride blocks moisture and sodium and is hard; an oxide top would let water reach the Al and the devices.

### B52: Mask 18: bonding pad
![cross-section](../figures/B/B52.svg)
- **Mask:** Mask 18, bonding pad. Dark field: clear windows over the pads.
- **What happens:** Resist patterned with an opening over the bond pad.
- **Why:** Last mask; defines the pad windows for wire bonding and probing.
- **How (typical):** Thick resist (1 to 3 µm), i-line, relaxed overlay [Xiao].
- **Watch out:** Resist coverage of the sharp passivation steps elsewhere.
- **Q&A:**
    1. *Total masks of Flow B?* 18 (with Mask 7 reused once for the N+ S/D implant).
    2. *Why is the bond pad opening smaller than the pad metal?* The passivation must overlap the pad edge to seal it and protect the metal edges from moisture and corrosion.

### B53: Etch bonding pad, strip PR
![cross-section](../figures/B/B53.svg)
- **Mask:** none (resist from Mask 18).
- **What happens:** Nitride and USG over the pad are etched down to the Metal 4 Al (through the TiN ARC); resist stripped. The pad Al is exposed.
- **Why:** Bond wires and probe needles need bare aluminium.
- **How (typical):** CF4/O2 or CHF3/O2 plasma; TiN ARC on the pad is removed in the same etch; O2 ash + solvent strip [Xiao].
- **Watch out:** Fluorine contamination of the Al pad (non-wettable AlF3, bond failures); remaining TiN on the pad.
- **Q&A:**
    1. *Why must the TiN ARC be removed from the pad?* Gold wire bonds to aluminium, not to TiN; leaving TiN gives weak bonds.
    2. *How is the end of the pad etch detected?* Optical emission endpoint (for example the drop of N or CN emission when the nitride clears, then of SiFx when the oxide clears).

### B54: Final cross-section
![cross-section](../figures/B/B54.svg)
- **Mask:** none.
- **What happens:** No processing: the completed structure. From bottom to top: p-wafer, P-epi with twin wells, STI, NMOS and PMOS with LDD, spacers and TiSi2, nitride + BPSG PMD, W contacts, four Al-Cu levels with W Via 1 and Via 2 plugs, Al-filled Via 3, USG/nitride passivation, open bond pad.
- **Why:** Summary of how each module contributes: STI (density), salicide (resistance), W plugs + CMP (vertical scaling, multilevel wiring), LDD (reliability).
- **How (typical):** Total process about 300 to 400 individual steps and about 6 to 10 weeks of fab cycle time in the late 1990s [Xiao; Quirk].
- **Watch out:** Cumulative defects: yield = product of the yields of all steps.
- **Q&A:**
    1. *List the three biggest differences from Flow A and the reason for each.* STI replaced LOCOS (no bird's beak, flat surface for sub-0.5 µm); salicide added (lower S/D and gate resistance); W plugs + CMP with 4 metal levels (fill small contacts, planarize for DUV focus, more wiring).
    2. *Why did Flow C replace Al-Cu and USG by Cu and low-k?* Interconnect RC delay began to dominate gate delay below about 0.25 µm; Cu has about 40 % lower resistivity than Al-Cu and low-k reduces capacitance.
    3. *A die has 10⁷ vias with failure probability 10⁻⁹ each. Yield loss from vias?* Expected failures = 10⁷ × 10⁻⁹ = 0.01, so yield ≈ e⁻⁰·⁰¹ ≈ 99 %.
