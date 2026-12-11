---
name: mechanical-hvac-fluids
description: Mechanical engineering, shaft torsion & stress (Von Mises), gear/belt transmissions, pipe fluid mechanics (Reynolds, Darcy-Weisbach head loss, pump hydraulic power), and HVAC thermodynamics/airflow (sensible cooling load, CFM/m3h duct sizing). Use for mechanical design, piping/pumps, or HVAC sizing.
---

# Mechanical, HVAC & Fluid Systems Engineering

Comprehensive mechanical, fluid-power, and HVAC engineering reference + deterministic Python calculator (`scripts/mech_hvac_calc.py`).

## Core Mechanical & Fluid Laws

### 1. Shaft Torsion & Power Transmission
- **Torque from power and RPM:** $T = \frac{9550 \cdot P_{\text{kW}}}{N_{\text{rpm}}}$ (N·m)
- **Solid circular shaft shear stress:** $\tau_{\max} = \frac{16 T}{\pi d^3}$
- **Gear / pulley ratio:** $i = \frac{z_2}{z_1} = \frac{N_1}{N_2} = \frac{T_2}{T_1 \cdot \eta}$

### 2. Pipe Flow, Darcy-Weisbach & Pump Power
- **Reynolds number:** $\text{Re} = \frac{\rho v D}{\mu}$ (Laminar $< 2300$, Turbulent $> 4000$).
- **Darcy-Weisbach head loss:** $h_f = f \frac{L}{D} \frac{v^2}{2g}$
- **Hydraulic & shaft pump power:**
  $$P_{\text{hyd}} = \rho g Q H, \quad P_{\text{shaft}} = \frac{\rho g Q H}{\eta_{\text{pump}}}$$

### 3. HVAC Sensible Load & Duct Sizing
- **Sensible heat transfer (SI):** $\dot{Q} = \dot{m} \cdot c_p \cdot \Delta T \approx 1.21 \cdot \dot{V}_{\text{L/s}} \cdot \Delta T_{\text{K}}$ (Watts)
- **Duct continuity:** $Q = A \cdot v$ (keep main trunk velocity $\le 5\text{–}7.5\text{ m/s}$ and branch runs $\le 3\text{–}4\text{ m/s}$ for low acoustic noise).

## Deterministic CLI
```bash
python scripts/mech_hvac_calc.py shaft --kw 7.5 --rpm 1450 --dia-mm 30
python scripts/mech_hvac_calc.py pump --flow-m3h 20 --head-m 25 --eff 0.72
python scripts/mech_hvac_calc.py hvac --airflow-ls 400 --delta-t-c 10
```
