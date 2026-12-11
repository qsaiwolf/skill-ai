# Architecture decision guide

Paraphrased from Twomey, printed pp. 27-71, with related requirements from the communications, converters, sensing, control, and firmware chapters.

## Peripheral inventory fields

For each endpoint capture function and stable ID, direction and data format, exact peripheral feature, min/typ/max rate, latency/jitter/concurrency, voltage and isolation, DMA/interrupt/timestamp/synchronization/buffering, startup/reset/fault behavior, package pin conflicts, external circuit, test access, and firmware owner.

## Throughput budget

Do not compare payload rate directly with advertised bus rate. Include framing, addressing, turnarounds, gaps, arbitration, retries, flow control, and simultaneous clients. State maximum planned utilization and buffer/service-time assumptions.

## Processing budget

```yaml
- id: workload_id
  trigger_rate_hz: 0
  deadline_s: 0
  operations_per_trigger: 0
  bytes_read_per_trigger: 0
  bytes_written_per_trigger: 0
  numeric_format: integer | fixed | float32 | float64
  accelerator_or_dma: none
  worst_case_concurrency: []
```

Account for conversion, copies, cache behavior, interrupts, OS scheduling, and communications. Use target measurements when margins are small or vendor benchmarks do not represent the workload.

## Controller cues

- MCU: peripheral-rich deterministic control, moderate compute, compact power and board footprint.
- MPU: OS, rich networking/UI, memory management, higher compute, greater boot/power complexity.
- FPGA/CPLD: parallel or cycle-deterministic work and unusual interfaces at higher tool and verification cost.
- Specialty SoC/controller: valuable when integrated analog, motor, radio, security, or media blocks remove real system risk.
- Multiple controllers: useful for distribution, safety/fault containment, independent timing, or specialized work; adds protocol, reset/rejoin, clock, update, and ownership complexity.

Compare the complete system; these are not automatic rules.

## Report headroom separately

CPU/accelerator time, memory capacity/bandwidth, bus utilization/buffers, pins/mux conflicts, DMA/interrupts, timers, converters, rail and sleep power, package/thermal, and update rollback all need their own margins.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
architecture: {pattern: "", rationale: ""}
controllers: []
peripheral_allocations: []
workloads: []
data_flows: []
memory_budget: []
power_states: []
clocks: []
boot_debug_test: []
assumptions: []
open_questions: []
verification_required: []
```
