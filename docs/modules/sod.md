# Spin-on dielectrics (SOD)

**What it is.** A liquid precursor (polymer or silicate in solvent) is spin-coated like resist, baked to remove solvent, and cured (crosslinked) at about 400 to 450 °C in N2 [Xiao; Wolf].

**Materials.**
- Spin-on glass (SOG, silicate or siloxane): used for local planarization in late-1980s/1990s Al processes.
- Low-k SOD (Flow C): hydrogen or methyl silsesquioxane (HSQ, MSQ; k about 2.7 to 3.0), organic polymers (for example SiLK; k about 2.6 to 2.7), porous versions (k about 2.2 to 2.5).

**Why low-k.** Line capacitance C ∝ k; RC delay, dynamic power (C·V²·f), and crosstalk all fall with k.

**Advantages.** Very low k achievable, excellent gap fill and planarization, simple tools.

**Problems.** Low mechanical strength and adhesion (cracking and delamination in CMP and packaging), moisture uptake, damage by O2 plasma (resist strip) and by etch, thermal expansion mismatch, cure shrinkage. These problems led most fabs to CVD carbon-doped oxide (SiCOH) from the 90 nm node onward, but the integration lessons (caps, low-damage strips, H2 pre-clean) apply to both.

**Integration in Flow C.** SiC seal → SOD → SiC etch stop → SOD → PE-TEOS cap (C113 to C118); cure in oxygen-free ambient (C115); reducing-chemistry resist strips (C123, C153); H2 pre-clean (C154).
