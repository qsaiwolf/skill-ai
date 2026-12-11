# Hardware-facing firmware guide

Paraphrased from Twomey, printed pp. 469-488, with related communication, ESD, sensing, driver, and control material.

## Initialization record

For each pin/peripheral record reset hardware state, bootloader state, application state, transition order, clock dependency, pull/drive/slew/open-drain, interrupt/DMA, safe external effect, fault behavior, source document, and verification.

## Driver contract

```yaml
- id: driver_id
  hardware: []
  ownership_and_concurrency: ""
  initialization: []
  operations: []
  timing_and_timeouts: []
  validation: []
  retry_and_recovery: []
  power_states: []
  diagnostics: []
  test_hooks: []
```

Test nominal, min/max values, malformed or CRC-bad input, absent device, NACK, partial transfer, stuck bus, timeout, reset mid-transaction, interrupt race, DMA completion/error, power cycle, cancellation, concurrent callers, and recovery failure.

## Input validity

Track raw value, engineering value, timestamp/age, range validity, rate validity, sensor/transport status, calibration status, and substituted/fallback state. Do not let a numeric sentinel masquerade as valid data.

Use bandwidth limiting, averaging, debounce, hysteresis, and time windows only with explicit signal dynamics and latency. ESD or EMI corruption may last longer than the initiating pulse; require stable recovery criteria.

## Watchdog design

Define independent clock/source, min/max feed window, monitored tasks and real progress conditions, scheduler and interrupt health, communication/control deadlines, reset outputs, retained fault record, boot-loop prevention, safe-state control, staged recovery, and fault-injection evidence.

## Multicontroller design

Define authoritative owner for each state/output, message schema/version, sequence numbers, timebase and synchronization, delivery/order/duplicate behavior, heartbeats, timeout, retransmission, reboot epoch, discovery/rejoin, coordinated update, degraded mode, and safe behavior during partition.

## Artifact skeleton

For hardware-validation stress modes, add `stress_workloads` records with:

- ID, purpose and linked rail/interface/package/EMC requirement IDs;
- firmware/build/configuration, seed/pattern, clock/drive/slew and peripheral modes;
- bank/core/memory/serial activity combinations, quiet victims, duty cycles, step and release timing;
- trigger marker/timebase, measured rail/temperature/error/reset counters and retained logs;
- bounded duration, current/temperature/error stop criteria, safe loads/outputs, watchdog/protection behavior;
- owner, setup, acceptance sources, repetitions and recovery evidence.

Test representative combinations, not just isolated peripherals; explain how the workload bounds expected use. Do not claim measured load edges without appropriate measurement. Test execution and code changes require the user's requested scope. This addition is an original synthesis of the package/PDN validation workflow in Ritchey, *Right the First Time*, Volume 2 (2007).

```yaml
schema_version: 1
project: project_id
initialization: []
drivers: []
input_validity: []
timeouts_and_recovery: []
watchdogs: []
multicontroller: []
diagnostics: []
fault_injection_tests: []
stress_workloads: []
assumptions: []
open_questions: []
verification_required: []
```
