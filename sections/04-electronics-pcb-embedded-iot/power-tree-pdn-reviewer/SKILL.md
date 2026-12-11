---
name: power-tree-pdn-reviewer
description: Design or audit embedded-system power trees, regulators, sequencing, protection, thermal behavior, power integrity, decoupling, and layout-critical current loops. Use for rail budgets, LDO or switching supply selection, PDN stability, bypassing, brownout, or mains-derived power integration; use the battery skill for cell/pack/runtime design.
---

# Power Tree and PDN Reviewer

Produce a rail-by-rail power contract covering normal, transient, startup/shutdown, and fault behavior. A regulator part number or capacitor list is not a complete design.

## Build the power-state model

For every source, converter, rail, and load collect min/nominal/max voltage, tolerance, average/peak/inrush/fault current, load-step profile, noise/ripple, startup, sequence, discharge, power-good, sleep/off behavior, efficiency, ambient/airflow, and fault protection.

Read [references/power-pdn-guide.md](references/power-pdn-guide.md) for calculations, evidence rules, and the artifact schema. Use `scripts/power_screen.py` for repeatable LDO and target-impedance screening.

## Review topology and parts

- Select LDO, buck, boost, buck-boost, isolated, module, or cascaded regulation from the entire operating range.
- Verify current datasheet limits, compensation/stability, mandated effective capacitance/ESR, magnetics, switching stress, layout, protection, and thermal conditions.
- Regulate near loads when distribution impedance consumes tolerance or creates interaction.
- Model reverse paths, prebias, startup into load, tracking, sequencing, brownout, hot plug, and discharge.
- Coordinate fuses and current limits so intended protection opens before wires, connectors, traces, windings, or components.

## Treat decoupling as spatial impedance

Separate at-pin high-frequency bypass, distributed grid capacitance, and regulator output capacitance. For actual capacitors verify DC-bias derating, temperature, tolerance, ESR, ESL, impedance/SRF, package/mounting inductance, ripple, and interaction with parallel values. Datasheet stability and PDN evidence override generic values.

For resonance, transient, or rail-noise questions read [references/pdn-modeling-and-measurement.md](references/pdn-modeling-and-measurement.md). Define the rail target at a named source/load/probe port, current spectrum or transient window, and operating state. Model regulator/distribution/board/package/die behavior at the scale supported by evidence, using actual load waveforms and effective mounted components. A board-probe pass cannot stand in for a die-side pass. Sum complex admittances; selecting the lowest capacitor impedance at each frequency misses antiresonance. Search worst-case peaks across corners and check ferrite bias, light-load resonance, and damping side effects.

`scripts/pdn_network.py` provides bounded lumped RLC screening, optional log-grid/local-refinement peak search, explicit port/corner labels, and complex two-port shunt-through S21 conversion using only Python's standard library. Its input schemas, commands, limitations, and measurement safety boundaries are in the reference. Route supplied Touchstone/VNA artifacts through `$s-parameter-network-auditor` when available. No solver or instrument integration is bundled; absent models or calibrated measurements remain explicit gaps.

Keep power and return loops compact. Place switcher hot-loop parts and feedback exactly as required, keep switch nodes away from victims, and reserve snubber/filter options only with a tuning and verification plan.

## Outputs

Create or update `embedded-design/power-tree.yaml` and provide a power tree diagram, rail/load budget, sequence dependency graph, regulator comparison, loss/thermal margins, fault/protection matrix, decoupling schedule, monitor/test points, placement/routing constraints, and verification plan.

Where relevant include model identity/conditions/band limits, source/board/package/die and transfer-impedance port views, network-audit IDs, complex impedance and resonance evidence, populated versus bare-board versus powered test states, safe measurement setup, raw data, uncertainty, and repeatable firmware load-step/activity profiles. Include signal-termination rail current and multiple-load coupling when material. Do not treat a scalar target-impedance check as transient or regulator-stability sign-off.

## Safety boundary

Mains or hazardous-voltage work requires product classification, markets, environment, insulation system, current standards, and qualified review. Prefer certified modules where appropriate. This skill may structure and inspect the design but must not claim safety certification or compliance.

Use existing KiCad skills for requested schematic/PCB implementation after the electrical contract is established.
