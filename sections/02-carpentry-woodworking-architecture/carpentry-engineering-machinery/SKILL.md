---
name: carpentry-engineering-machinery
description: Master carpentry, woodworking science, structural & mechanical engineering laws, joinery physics, lumber/cutlist math, CNC/machinery speeds & feeds, and workshop safety. Use for furniture design, structural timber beams, joinery selection, wood movement compensation, cutlist nesting, or woodworking machine setup.
---

# Carpentry, Woodworking Science & Engineering Laws

Comprehensive practitioner reference + deterministic engineering calculator (`scripts/wood_eng_calc.py`) covering wood science, structural mechanics, joinery geometry, machinery parameters, and shop safety.

## Core Engineering & Physics Laws

### 1. Wood Moisture & Dimensional Movement
Wood is hygroscopic and anisotropic: tangential movement (across growth rings) is roughly $2\times$ radial movement; longitudinal movement is negligible ($\approx 0.1\%\text{–}0.2\%$).
- **Linear dimensional change:**
  $$\Delta W = W \cdot c \cdot \Delta MC$$
  where $W$ is width across grain, $c$ is species tangential or radial shrinkage coefficient per $1\%$ moisture content change (typical $c_T \approx 0.0020\text{–}0.0036$, $c_R \approx 0.0010\text{–}0.0020$), and $\Delta MC$ is moisture change (%).
- **Indoor EMC rule of thumb:** Climate-controlled interiors stabilize near $6\%\text{–}9\%$ EMC ($\pm 2\%\text{–}3\%$ seasonal swing); unconditioned spaces swing $4\%\text{–}6\%$ MC.
- **Anti-splitting rules:** Never glue solid cross-grain panels wider than ~100 mm (4 in); float panels in grooves with expansion clearance; mount solid tabletops with figure-8 fasteners, Z-clips, or slotted buttons; glue breadboard ends at center tenon only with elongated outer peg slots.

### 2. Structural Timber & Beam Mechanics
For rectangular timber section of width $b$ and depth (height) $h$:
- **Area:** $A = b \cdot h$
- **Moment of inertia (strong axis):** $I = \frac{b h^3}{12}$ (doubling beam depth $h$ increases stiffness $8\times$ and bending strength $4\times$!)
- **Section modulus:** $S = \frac{I}{h/2} = \frac{b h^2}{6}$
- **Bending stress:** $\sigma = \frac{M}{S} \le F_b'$ (where $M_{\max,\text{UDL}} = \frac{w L^2}{8}$ and $M_{\max,\text{point}} = \frac{P L}{4}$ for simply supported span $L$).
- **Deflection limits:**
  - Simply supported UDL: $\delta = \frac{5 w L^4}{384 E I}$
  - Simply supported center point load: $\delta = \frac{P L^3}{48 E I}$
  - Bookshelf / cabinet span serviceability limit: $\delta \le L / 360$ (or Sagulator guideline $\le 0.5\text{ mm/m}$ visual sag).
- **Horizontal shear stress:** $\tau_{\max} = \frac{3 V}{2 A}$ (critical on short, heavily loaded beams near supports).
- **Euler column buckling:** $P_{\text{cr}} = \frac{\pi^2 E I_{\min}}{(K L)^2}$ (for slenderness ratio $L/d$).

### 3. Joinery Geometry & Mechanical Rules
- **Mortise & Tenon:** Tenon thickness $\approx \frac{1}{3}$ of rail thickness (bounded by standard chisel/mortiser sizes); tenon length $\ge 2.5\times$ to $3\times$ thickness (keep $\ge 3\text{ mm}$–$6\text{ mm}$ solid web behind blind mortises); haunch depth $\approx$ groove depth to prevent twisting and end-grain blowout near leg tops.
- **Dovetails:** Hardwood slope $1:7$ to $1:8$; Softwood slope $1:5$ to $1:6$.
- **Long-grain vs End-grain glue:** PVA wood glue develops full shear strength on long-grain-to-long-grain joints (with $0.05\text{–}0.15\text{ mm}$ tight fit and uniform clamping pressure ~100–150 PSI); end-grain absorbs glue and yields $<25\%$ strength without mechanical reinforcement (tenons, dowels, splines, biscuits, loose tenons).
- **Fastener pilot & edge distance:** Keep screws $\ge 1.5\times$–$2\times$ diameter from edges; pre-drill hardwoods to minor thread diameter; never drive screws directly into end grain without cross-dowels or pocket-hole angular engagement into long grain.

### 4. Machinery, Tooling & CNC Feeds/Speeds
- **Cutting Speed / Rim Speed:** $V = \frac{\pi \cdot D \cdot \text{RPM}}{1000}$ (m/min).
- **CNC Router Feed Rate:** $F = \text{RPM} \cdot z \cdot f_z$, where $z$ is flute count and $f_z$ is chip load per tooth (hardwood typical $0.08\text{–}0.25\text{ mm/tooth}$ depending on bit diameter; too low $f_z$ causes burning/rubbing and dulls carbide!).
- **Table Saw & Rip Safety:** Use riving knife/splitter on every through-rip; never trap offcuts between blade and rip fence during crosscuts; set blade height ~3–6 mm above stock top; positive/neutral hook angle for ripping, low/negative hook ($0^\circ$ to $-5^\circ$) for crosscut/sliding miter/melamine.
- **Jointer & Planer Workflow:** Reference face flat on jointer first -> square one reference edge against fence -> thickness planer opposite face parallel -> table saw rip final width -> crosscut to length. Keep blanks $\ge 300\text{ mm}$ (12 in) long before machine planing/jointing.
- **Dust Collection:** Fine hardwood/MDF dust ($<2.5\text{ }\mu\text{m}$) requires $\ge 400\text{–}650\text{ CFM}$ at large stationary tools (100–150 mm duct) + P100/FFP2–3 respiratory protection.

## Deterministic Calculator CLI
Run `scripts/wood_eng_calc.py` instead of doing mental engineering math:
- `beam`: Calculate bending stress, deflection, span/360 check, and safety factor.
- `movement`: Calculate seasonal expansion/contraction across wood width by species.
- `boardfeet`: Compute board feet and volume with waste factor.
- `cutlist`: 1D kerf-aware stock nesting (First-Fit Decreasing).
- `cnc`: Compute CNC feed rate, chip load, and rim speed.
