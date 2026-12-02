# Lithography

**Sequence (one loop).** Clean / dehydration bake → HMDS prime → resist spin coat → soft bake → align → expose → post-exposure bake (PEB) → develop → hard bake → inspect (CD, overlay, defects) → etch or implant → resist strip. Flow C splits a loop into four listed steps; Flows A and B group them.

**Resolution and depth of focus (Rayleigh).** R = k1·λ/NA, DOF = k2·λ/NA². Examples: g-line 436 nm, i-line 365 nm (Flow A, early B), KrF 248 nm (late B, C), ArF 193 nm (C critical layers at 90 nm) [Xiao; Quirk].

**Resists.**
- DNQ/novolac positive resist (g/i-line): the inhibitor DNQ converts to a soluble acid on exposure.
- Chemically amplified resist (KrF/ArF): a photo-acid generator releases acid that catalyses deprotection during PEB (gain about 100 to 1000 reactions per acid). Sensitive to airborne bases (T-topping, resist poisoning).

**Masks.** Clear field versus dark field (see [masks.md](../masks.md)); reduction reticles (4× or 5×); OPC and phase-shift masks for sub-wavelength features.

**Exposure tools.** Contact/proximity printers → 1:1 projection scanners → steppers (5×/10×) → step-and-scan (4×).

**Key effects.** Standing waves and swing curve (thin-film interference), reflective notching (BARC needed), proximity effects (OPC), depth-of-focus loss over topography (one reason for CMP).

**Defects.** Particles, scumming, pattern collapse, T-topping, misalignment, CD out of specification (rework before etch).
