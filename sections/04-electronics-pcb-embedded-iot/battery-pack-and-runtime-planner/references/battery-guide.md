# Battery system guide

Paraphrased from Twomey, printed pp. 159-194, with power and domain constraints from Chapters 4 and 13.

## Load-state model

Include active compute, radio TX/RX, display, sensing, actuator, idle, sleep, off/leakage, startup, and exceptional states. Record current or power, duration/frequency, supply voltage, converter efficiency, and concurrency. Average current alone does not prove pulse capability or absence of brownout.

## Cell comparison fields

- exact manufacturer part and revision;
- chemistry and form factor;
- nominal/full/cutoff voltage;
- capacity and energy under cited test conditions;
- continuous and pulse current;
- internal resistance versus state of charge, temperature, and age;
- charge method and limits;
- self-discharge, storage state, cycle/calendar life;
- operating, charging, and storage temperature;
- safety features, approvals, transport evidence, availability, and alternates.

## Pack definition

```yaml
topology: {series: 1, parallel: 1}
cells: []
voltage_window_v: {full: 0, nominal: 0, cutoff: 0}
capacity_ah: 0
energy_wh: 0
protection:
  cell_overvoltage: null
  cell_undervoltage: null
  charge_overcurrent: null
  discharge_overcurrent: null
  short_circuit: null
  temperatures: []
  fuses: []
balancing: {}
sensing: {}
connector_and_wiring: {}
mechanical_and_thermal: {}
```

Parallel high-current paths require matched interconnect resistance and fault containment. Series cells require cell-level monitoring/protection and often balancing. Define what occurs if a sensor, FET, fuse, communication link, or cell opens/shorts.

## Charger and power path

Capture exact chemistry/profile, voltage and tolerance, current and thermal limit, precharge, constant-current/constant-voltage or other phases, timers, termination, recharge, temperature qualification, input source limits, power-path/load-sharing behavior, reverse current, battery absence, deeply discharged pack, watchdog, faults, and indication.

## Smart battery and host policy

State of charge and health are estimates. Define calibration, learning, persistence, cycle counting, event log, authentication, balancing, communication, missing/implausible data, and host fallback behavior.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
use_scenarios: []
load_states: []
runtime_cases: []
cell_candidates: []
pack: {}
bms_and_protection: {}
charger_and_power_path: {}
mechanical_and_thermal: {}
host_policy: {}
transport_storage_disposal: {}
assumptions: []
open_questions: []
verification_required: []
```
