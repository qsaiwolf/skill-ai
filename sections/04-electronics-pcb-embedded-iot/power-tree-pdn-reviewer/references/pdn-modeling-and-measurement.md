# PDN models, resonance, and measurement

## Model the question at the right scale

Start with allowed rail variation after DC tolerance, regulation, ripple and other allocations, and a defensible load-current waveform or spectrum. `allowed_droop / load_step` is a screening target, not a complete frequency-dependent specification or transient solution. Record the source, load and probe ports and which regulator, distribution, board, package and die effects are represented. Preserve regulator-side, board-pad, package/ball, die-side and transfer-impedance views when the evidence supports them; a pass at one plane does not pass another.

Use effective capacitance at operating bias/temperature/tolerance/aging, ESR and **mounted** loop inductance, including shared paths. For parallel branches add complex admittances; phase cancellation can create an impedance peak above individual branch magnitudes. Do not draw the network response as the minimum of capacitor magnitude curves. Sweep credible corners and optimize the maximum impedance over the acceptance band, not nominal dips. Check sampling resolution around resonances and verify the model's band of validity.

Separate regulator control-loop behavior, distributed planes and coupling, package/die networks, and nonlinear loads from a simple RLC approximation. Model completeness and relevant transients matter more than a capacitor count. Plane capacitance can contribute but does not replace all mounted bypass or establish a distributed PDN response.

Ferrite filtering requires impedance-versus-frequency data at actual DC bias, source and load impedance, and capacitor parasitics. Examine light-load resonance and damping; a damping change can reduce filtering, increase dissipation, or alter stability. Do not assume a rated current or one zero-bias impedance value establishes useful suppression. [ADI AN-1368](https://www.analog.com/en/resources/app-notes/an-1368.html) supports these checks; its example component values and percentage rules are not universal requirements.

## Measurement state and safety

Distinguish bare PCB plane/interconnect measurements, passively populated unpowered boards, and powered operating systems. Record population, jumper/regulator state, rail loading, model boundaries, and reference plane; those states are not interchangeable.

For a two-port shunt-through measurement, plan access, equal real port reference impedances, calibrated/de-embedded fixture, usable frequency/dynamic range, cable/common-ground current paths, injection level, and uncertainty. For powered measurements, verify instrument port ratings and manufacturer-approved DC protection/isolation/bias arrangements before connecting. Never lift protective earth to fix a ground loop. Do not infer safe setup from a conversion script.

Save raw complex data, calibration identity/date, reference planes, fixture/cable configuration, instrument settings, DUT revision/state, temperature/bias/load, repeatability and uncertainty. Compare like configurations. Low impedance, near-unity S21, fixture residuals, noise and ground paths can dominate error. A mathematical conversion does not prove calibration or DUT behavior.

## Bundled network helper

```sh
python3 SKILL_DIR/scripts/pdn_network.py network network.json
```

Python 3.10+ standard library only. Replace `SKILL_DIR` with the actual skill directory. Input example (illustrative, not a recommended capacitor network):

```json
{
  "conditions": "Illustrative effective values at one stated bias/temperature; mounted ESL included",
  "observation_port": "board_load_pad",
  "corner_id": "nominal_example",
  "valid_min_hz": 1000,
  "valid_max_hz": 10000000,
  "frequencies_hz": [1000, 10000, 100000, 1000000, 10000000],
  "common_series": {"r_ohm": 0.001, "l_h": 1e-10},
  "branches": [
    {"id": "bulk", "count": 1, "r_ohm": 0.02, "l_h": 2e-9, "c_f": 1e-5},
    {"id": "local", "count": 4, "r_ohm": 0.01, "l_h": 5e-10, "c_f": 1e-7}
  ],
  "target_ohm": 0.05,
  "peak_search": {
    "min_hz": 1000,
    "max_hz": 10000000,
    "points_per_decade": 100,
    "refinement_iterations": 30
  }
}
```

Topology is common series R+L followed by parallel series RLC/RL branches. For each branch, `Z = R + j*(2*pi*f*L - 1/(2*pi*f*C))`; `c_f: null` explicitly selects RL and omits the capacitive term. `count` means identical independent parallel branches (default 1), not extra capacitors sharing an unmodeled inductance. `Ztotal = Rcommon + j*2*pi*f*Lcommon + 1/sum(count/Zbranch)`. Optional `observation_port` and `corner_id` are labels, not model validation.

R must be positive to avoid singular ideal lossless branches; L is nonnegative and C is positive or explicit null. Common series R/L default to zero only if the entire `common_series` field is omitted. Frequencies must be positive, strictly increasing and within the explicitly declared valid band. The conditions/band are user assertions, not independently validated. Optional `target_ohm` adds exceedance flags. Optional `peak_search` requires an in-band positive range, positive integer points per decade and refinement iterations. It performs a dense logarithmic scan followed by local golden-section refinement; it can reduce grid-skipping risk for this lumped model but cannot prove a global physical PDN maximum. Run separate, identified inputs for tolerance/bias/temperature/mounting/package corners. No overall sign-off is emitted.

## Complex S21 conversion helper

```sh
python3 SKILL_DIR/scripts/pdn_network.py shunt-s21 measured.csv --metadata setup.json
```

CSV must use **linear complex** S21, not dB/magnitude alone or Touchstone syntax:

```csv
frequency_hz,s21_real,s21_imag
1000000,0.00398406374501992,0
```

Required metadata example:

```json
{
  "topology": "two_port_shunt_through",
  "reference_ohm": 50,
  "valid_min_hz": 100000,
  "valid_max_hz": 10000000,
  "calibration": "Illustrative only; replace with actual calibration evidence",
  "reference_plane": "DUT fixture terminals after documented de-embedding",
  "fixture": "Record fixture identity and correction validation",
  "dut_state": "Unpowered passive test impedance"
}
```

For equal real port references, `Z = (Z0/2) * S21 / (1-S21)`. [Keysight's measurement-method documentation](https://helpfiles.keysight.com/csg/e5061b/quick_start_guide/impedance_measurement/measurement_procedure.htm) gives the 50-ohm case and distinguishes series, shunt and reflection methods. This helper generalizes the same algebra to supplied Z0; it cannot convert series/reflection data with this formula. The example represents 0.1 ohm at 50-ohm references. Missing phase/metadata, wrong topology, invalid band or near-singular S21 is rejected. Near-unity sensitivity is flagged, but that flag is not an uncertainty analysis.

Both commands read only supplied files and print JSON. Invalid inputs exit nonzero; valid calculations exit zero even when a target is exceeded. `converted_not_validated` means algebraic conversion, not a bench test or a validated measurement. No instruments, models or external solvers are bundled.

## Artifact additions

In each relevant rail record include `pdn_ports`, `pdn_models`, `network_audit_ids`, `impedance_evidence`, `resonance_and_damping`, `load_waveforms`, and `measurement_states`, with stable IDs, source/revision/hash, conditions, validity band, represented/omitted effects, target/current convention, raw result locations, uncertainty, and verification status. Link firmware workload IDs and stack-up/package revisions. Preserve failed or stale results and assign revalidation after a dependent change.

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), PDN and measurement discussions, with the primary-source qualifications above. No historical numerical table or measurement accuracy claim is adopted as a general rule.
