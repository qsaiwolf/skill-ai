# EMC and ESD review guide

Paraphrased from Twomey, printed pp. 195-243 and PCB pp. 458-461.

## Common sources

Fast digital outputs and clocks, switch nodes and magnetics, bridge and motor current, relay contacts, oscillators, radios, display/camera links, charge pumps, cable common-mode current, ground discontinuities, ESD/surge, and external RF or magnetic fields.

## Common victims

High-impedance sensor nodes, references, ADC inputs, crystal/clock/reset, comparators and interrupt inputs, communication receivers, RF front ends, control-loop feedback, power-good/enable, and long external conductors.

## Mitigation families

- Silence: slower edge/clock, source damping, snubber, lower loop inductance, quiet mode.
- Contain: small loops, close reference, shield, bonded heat sink/enclosure, filtered penetration.
- Protect: clamp, filter, common-mode element, isolation, robust receiver/protocol.
- Desensitize: lower impedance, bandwidth limit, hysteresis, averaging/time qualification, error detection/retry.
- Separate: distance, orientation, layer/reference choice, floor planning, cable routing.

## PCB review

Keep signals over continuous references. Place noisy and sensitive blocks deliberately. Keep switch nodes compact and away from references/analog. Place ADC filters and reference bypass locally. For differential links, choose coupling/spacing with the actual impedance, loss, local skew and reference geometry; tighter is not universally better. Provide appropriate return connections at layer/reference transitions. Ground fills and guard traces help only when well connected with geometry appropriate to the band and free of isolated islands or unintended resonances.

## Cable and enclosure review

Record cable type, pair assignment, shield and connector-shell bond at each end, chassis/circuit-ground relationship, common-mode path, isolation, entry filter, ferrites, and ESD/surge. Review seams, apertures, ventilation, conductive coatings, gaskets, display openings, and every conductor crossing a shield boundary.

## ESD port sequence

1. Identify accessible strike points and both polarities.
2. Define normal signal range and interface capacitance/impedance budget.
3. Select protection using current device curves, not nominal clamp labels alone.
4. Put the first protection at the entry with short strike and return paths.
5. Add tolerable series impedance/common-mode/filtering to limit current.
6. Route the surge return away from functional victims.
7. Define acceptable behavior during and after the event.
8. Validate with the applicable contact/air setup, operating mode, cable configuration, and repeated strikes.

## Finding format

```yaml
- id: emc_finding_id
  source: {id: "", spectrum_or_transient: ""}
  medium: {type: "", physical_path: ""}
  victim: {id: "", susceptibility: "", symptom: ""}
  evidence: []
  severity: critical | high | medium | low
  mitigation_options: []
  selected_action: ""
  owner_artifact: schematic | pcb | firmware | mechanical | test
  verification: []
```

## Test/debug plan

List product modes, clocks, converter loads, motor/load states, cables, enclosure state, detectors/bandwidths, antennas or probes, frequency ranges, immunity/ESD points, pass criteria, and evidence paths. Correlate spectral peaks with clock/switching fundamentals and harmonics, but verify causality by controlled state changes or probing.
