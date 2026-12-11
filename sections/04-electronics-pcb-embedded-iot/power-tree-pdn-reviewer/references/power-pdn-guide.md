# Power and PDN guide

Paraphrased from Twomey, printed pp. 127-157 and PCB pp. 432-438, 461.

## Rail record

```yaml
- id: rail_id
  source_id: source_or_converter
  voltage_v: {min: 0, nominal: 0, max: 0}
  allowed_ripple_vpp: 0
  allowed_transient_droop_v: 0
  pdn_ports: []
  target_impedance: {observation_port: "", current_definition: "", frequency_or_time_window: ""}
  loads: []
  current_a: {average: 0, peak: 0, inrush: 0, fault: 0}
  startup: {}
  shutdown: {}
  sequence_dependencies: []
  protection: {}
  decoupling: {}
  network_audit_ids: []
  monitoring: {}
  pcb_constraints: []
  verification: []
```

## Converter review

Check input/output range with tolerance and transients, topology limits, duty/dropout, operating modes, quiescent/shutdown current, efficiency, switch/diode/inductor/capacitor stress, current limit, short behavior, startup, soft start, prebias, reverse current, power-good, thermal path, and loop stability.

For LDOs calculate worst dissipation `(Vin - Vout) * Iout`, dropout at temperature/current, junction rise, and capacitor stability. For switchers use vendor equations/models and verify hot-loop/feedback layout. Cascading a switcher and LDO is credible only if headroom, heat, PSRR versus switching frequency, and transient response close.

## Protection and weakest link

List every element in a fault-current path: source, cell/supply, fuse or e-fuse, cable, connector, trace/via, switch, inductor/transformer, and load. Compare continuous, inrush/pulse, interrupt, temperature, and fault ratings. The intended protective element must clear safely before another element becomes the fuse.

## PDN and decoupling

- At-pin bypass supplies the smallest high-frequency current loop.
- Grid capacitance supports distributed loads and connection impedance.
- Regulator output capacitance supports control-loop stability and lower-frequency transients.

Calculate target impedance as `allowed transient droop / load step`, preserving the observation port, current definition and time/spectral allocation. Compare source, board, package, die and transfer views with a frequency-dependent network when risk justifies it, then cross-check the relevant workload transient. Do not assume a board-probe pass, plane-pair capacitance, or a universal capacitor recipe is enough.

The book offers screening heuristics for capacitor values, value spacing, and voltage-rating margins. Mark them `screening_only`; exact IC/regulator/vendor/PDN evidence wins.

## Mains-derived power checklist

Identify line/neutral/earth, accessible parts, hazardous and extra-low-voltage regions, isolation barrier, creepage/clearance, protective earth or double insulation, fuse/disconnect, component safety ratings, enclosure/fire behavior, leakage/touch current, abnormal/single faults, and current standards. Do not design from remembered numeric distances.

## Top-level artifact

```yaml
schema_version: 1
project: project_id
sources: []
converters: []
rails: []
loads: []
power_states: []
sequencing: []
protection_paths: []
thermal_cases: []
assumptions: []
open_questions: []
verification_required: []
```
