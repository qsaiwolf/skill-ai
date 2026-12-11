---
name: electrical-power-systems-nec
description: Electrical power systems engineering, 1-phase/3-phase AC circuit laws, conductor sizing and voltage drop (NEC/IEC), power factor correction, transformer & motor load calculations, short-circuit/breaker coordination, grounding, and solar PV/battery sizing. Use for electrical panels, motors, feeders, solar/UPS systems, or electrical code checks.
---

# Electrical Power Systems & NEC/IEC Engineering

Comprehensive electrical power engineering reference + deterministic Python calculator (`scripts/elec_power_calc.py`).

## Core Electrical Laws & Formulas

### 1. Single-Phase & Three-Phase AC Power
- **Single-phase apparent, real, reactive power:**
  $$S = V \cdot I, \quad P = V \cdot I \cdot \cos\phi, \quad Q = V \cdot I \cdot \sin\phi, \quad S^2 = P^2 + Q^2$$
- **Three-phase (balanced line-to-line voltage $V_L$, line current $I_L$):**
  $$S = \sqrt{3} \cdot V_L \cdot I_L, \quad P = \sqrt{3} \cdot V_L \cdot I_L \cdot \cos\phi$$
- **Full-load current:**
  - 1-phase: $I = \frac{P}{V \cdot \cos\phi \cdot \eta}$
  - 3-phase: $I = \frac{P}{\sqrt{3} \cdot V_L \cdot \cos\phi \cdot \eta}$

### 2. Voltage Drop & Conductor Sizing (NEC / IEC)
- **Single-phase voltage drop (one-way length $L$):**
  $$\Delta V_{1\phi} = 2 \cdot I \cdot L \cdot (R \cos\phi + X \sin\phi)$$
- **Three-phase voltage drop:**
  $$\Delta V_{3\phi} = \sqrt{3} \cdot I \cdot L \cdot (R \cos\phi + X \sin\phi)$$
- **Recommended NEC limits:** $\le 3\%$ for branch circuits, $\le 5\%$ combined feeder + branch circuit.
- **Continuous load rule (NEC 210.20 / 215.3):** Breaker / OCPD $\ge 125\%$ of continuous load ($3+$ hours) $+ 100\%$ of non-continuous load.

### 3. Power Factor Correction
To improve power factor from $\cos\phi_1$ to $\cos\phi_2$ for real load $P$ (kW):
$$Q_C = P \cdot \left(\tan\phi_1 - \tan\phi_2\right) \text{ [kVAR]}$$
Capacitive reactance per phase (delta or wye bank at $f$ Hz): $C = \frac{Q_C}{2\pi f V^2}$.

### 4. Transformers, Motors & Fault Current
- **Transformer full-load current:** $I_{\text{FL}} = \frac{\text{kVA} \cdot 1000}{\sqrt{3} \cdot V_L}$
- **Available bolted 3-phase fault current (transformer secondary):**
  $$I_{\text{sc}} \approx \frac{I_{\text{FL}}}{Z_{\text{pu}}}$$
  Verify breaker interrupting rating (AIC / kA) strictly exceeds $I_{\text{sc}}$.

### 5. Solar PV & Battery Bank Sizing
- **Required array peak power (Wp):** $P_{\text{PV}} = \frac{E_{\text{daily,Wh}}}{\text{PSH} \cdot \eta_{\text{sys}}}$ (typical $\eta_{\text{sys}} \approx 0.75\text{–}0.82$).
- **Battery bank capacity (Ah at system voltage $V_{\text{sys}}$):**
  $$C_{\text{Ah}} = \frac{E_{\text{daily,Wh}} \cdot N_{\text{autonomy}}}{V_{\text{sys}} \cdot \text{DoD} \cdot \eta_{\text{inv}}}$$
  (LiFePO4 typical $\text{DoD} = 0.80$; Lead-acid $\text{DoD} = 0.50$).

### 6. Electrical Safety & Grounding
- Lockout/Tagout (LOTO) + zero-energy verification (Live-Dead-Live test) before servicing.
- Arc flash / PPE boundary checks (NFPA 70E / IEEE 1584); GFCI/RCD $\le 5\text{ mA}$ (personnel) or $30\text{ mA}$ (IEC).

## Deterministic CLI
```bash
python scripts/elec_power_calc.py current --phase 3 --kw 15 --voltage 400 --pf 0.85 --eff 0.92
python scripts/elec_power_calc.py vdrop --phase 3 --current 30 --length-m 60 --voltage 400 --area-mm2 10
python scripts/elec_power_calc.py pf --kw 100 --pf-old 0.72 --pf-new 0.95
python scripts/elec_power_calc.py solar --daily-wh 12000 --psh 5.0 --sys-v 48 --days 2
```
