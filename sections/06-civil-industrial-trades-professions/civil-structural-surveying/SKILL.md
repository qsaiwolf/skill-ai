---
name: civil-structural-surveying
description: Civil & structural engineering laws, concrete mix & rebar estimation, shallow footing soil bearing capacity, Manning open-channel hydraulics, retaining wall stability, and surveying slope/leveling math. Use for foundations, drainage channels, concrete takeoffs, or site grading.
---

# Civil, Structural & Surveying Engineering

Comprehensive civil engineering reference + deterministic Python calculator (`scripts/civil_eng_calc.py`).

## Core Civil & Hydraulics Laws
- **Shallow footing bearing check:** $q_{\text{actual}} = \frac{P_{\text{service}}}{B \cdot L} \le q_{\text{allowable}}$.
- **Manning open-channel flow:**
  $$Q = \frac{1}{n} \cdot A \cdot R_h^{2/3} \cdot S^{1/2}, \quad R_h = \frac{A}{P_w}$$
- **Concrete volume & waste:** $V = L \cdot W \cdot H \cdot (1 + \text{waste})$, standard slab rebar minimum temperature/shrinkage ratio $\rho_{\min} = 0.0018$ (Grade 60).
- **Retaining wall safety factors:** Overturning $FS_{\text{OT}} \ge 2.0$, Sliding $FS_{\text{SL}} \ge 1.5$.

## Deterministic CLI
```bash
python scripts/civil_eng_calc.py footing --load-kn 450 --b-m 1.5 --l-m 1.5 --qa-kpa 220
python scripts/civil_eng_calc.py manning --width-m 1.2 --depth-m 0.6 --slope 0.005 --n 0.013
python scripts/civil_eng_calc.py concrete --l-m 10 --w-m 6 --h-m 0.2 --waste-pct 8
```
