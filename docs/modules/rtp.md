# Rapid thermal processing (RTP)

**What it is.** Single-wafer heating by tungsten-halogen lamps (or arc lamps/lasers in later nodes) at 50 to 250 °C/s, holding seconds at temperature, then fast cooling. Minimizes thermal budget (D·t) while achieving high temperature [Xiao; Plummer].

**Uses in the flows.**

| Use | Conditions (typical) | Steps |
|---|---|---|
| S/D activation | 1000 to 1050 °C, 10 to 30 s (B); spike 1000 to 1075 °C, ~0 s hold (C) | B24, C86 |
| Ti salicide | RTP 1: 650 to 700 °C (C49); RTP 2: 800 to 900 °C (C54) | B25 |
| Co salicide | RTP 1: 450 to 550 °C; RTP 2: 700 to 850 °C | C89 |
| Thin gate oxide (RTO) | 1000 to 1100 °C, O2/N2O | C48 option |
| BPSG reflow (RTP version) | 900 to 1000 °C, tens of s | B26 option |

**Why it matters.** Junction depth scales with √(Dt); activation is fast at high T. Short time at peak T gives high activation with little diffusion.

**Problems.** Temperature measurement (pyrometry depends on emissivity), pattern effects (different film stacks absorb differently), slip from radial gradients, wafer-to-wafer repeatability.

**Later developments.** Flash lamp and laser annealing (milliseconds or less) for 65 nm and beyond (see [today.md](../today.md)).
