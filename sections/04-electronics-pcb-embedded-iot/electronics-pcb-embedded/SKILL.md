---
name: electronics-pcb-embedded
description: Analog/digital electronics engineering, PCB layout & trace ampacity (IPC-2152/2221), filters & resonance, MOSFET/op-amp sizing, thermal junction budgets, signal integrity, and embedded communication buses (I2C, SPI, UART, CAN, RS-485). Use for schematic design, PCB reviews, power trees, or firmware hardware bring-up.
---

# Electronics, PCB Design & Embedded Hardware Engineering

Comprehensive electronics engineering reference + deterministic Python calculator (`scripts/pcb_elec_calc.py`).

## Core Electronics & PCB Laws

### 1. Analog Filters, Impedance & Resonance
- **RC low-pass / high-pass cutoff (-3 dB):** $f_c = \frac{1}{2\pi R C}$
- **LC tank resonance:** $f_0 = \frac{1}{2\pi \sqrt{L C}}$
- **Op-amp non-inverting gain:** $A_v = 1 + \frac{R_f}{R_g}$; **Closed-loop bandwidth:** $\text{BW} = \frac{\text{GBW}}{A_v}$.
- **Voltage divider with load:** Always verify divider current $\ge 10\times$ downstream ADC/comparator input bias/leakage current.

### 2. PCB Trace Width & Ampacity (IPC-2221)
$$I = k \cdot \Delta T^{0.44} \cdot A^{0.725}$$
where $A = W \cdot T_{\text{cu}}$ in $\text{mil}^2$ (1 oz Cu $\approx 1.37\text{ mil} \approx 35\text{ }\mu\text{m}$), $k = 0.048$ (external layers) or $k = 0.024$ (internal layers).

### 3. Power Dissipation & Thermal Junction Budget
$$T_j = T_a + P_{\text{loss}} \cdot R_{\theta JA} \le T_{j,\max}$$
- **Linear regulator (LDO) heat:** $P = (V_{\text{in}} - V_{\text{out}}) \cdot I_{\text{load}}$. Use buck converter when $(V_{\text{in}} - V_{\text{out}}) \cdot I > 0.5\text{ W}$.
- **MOSFET conduction loss:** $P_{\text{cond}} = I_{\text{rms}}^2 \cdot R_{\text{DS(on)}}(T_j)$ (remember $R_{\text{DS(on)}}$ increases ~1.4–1.7× at $125^\circ\text{C}$!).

### 4. Embedded Bus & Signal Integrity Rules
- **I2C pull-up resistor limits:**
  - $R_{p,\min} = \frac{V_{DD} - V_{OL,\max}}{I_{OL}}$, $R_{p,\max} = \frac{t_r}{0.8473 \cdot C_{\text{bus}}}$
- **SPI / Clock edges:** Keep trace rise time vs electrical length checked: if $t_r < 2 \cdot t_{\text{pd}}$ ($\sim 6\text{ in/ns}$ on FR4), treat trace as a transmission line ($Z_0 \approx 50\text{ }\Omega$ single-ended, $90\text{–}100\text{ }\Omega$ differential USB/Ethernet, $120\text{ }\Omega$ CAN/RS-485).
- **Decoupling:** Place $100\text{ nF}$ MLCC within $<2\text{ mm}$ of every IC VCC/GND pin pair with direct via to continuous ground plane.
- **ESD & Flyback Protection:** TVS diodes on all external connectors; reverse flyback Schottky/fast diode across every inductive load (relays, solenoids, DC motors).

## Deterministic CLI
```bash
python scripts/pcb_elec_calc.py rc --r-ohm 10000 --c-uf 0.1
python scripts/pcb_elec_calc.py ipc2221 --current 3.0 --oz 1.0 --temp-rise-c 15 --layer external
python scripts/pcb_elec_calc.py thermal --ta-c 40 --power-w 1.8 --rja 45
python scripts/pcb_elec_calc.py i2c --vdd 3.3 --cbus-pf 120 --mode fast
```
