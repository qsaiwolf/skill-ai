---
name: embedded-system-architect
description: Select or review MCU, MPU, FPGA, CPLD, SoC, ASIC, and multicontroller embedded-system architectures using peripheral, pin, throughput, latency, memory, power, package, toolchain, lifecycle, and sourcing evidence. Use for controller selection and system partitioning, not for detailed PCB layout or isolated component questions.
---

# Embedded System Architect

Produce a defensible compute/control architecture and exact feasibility matrix before detailed schematic work.

## Establish the workload

Inspect existing requirements and artifacts. Inventory:

- sensors, actuators, user interfaces, storage, radios, wired links, clocks, programming/debug, and safety functions;
- data format, peak/average rate, latency, jitter, simultaneity, buffering, and error/retry behavior;
- algorithms per sample/frame, numeric precision, memory movement, and hard real-time deadlines;
- boot, update/rollback, security, diagnostics, power-state, wake-time, thermal, package, manufacturing, and lifecycle needs.

Use [references/architecture-guide.md](references/architecture-guide.md) for decision criteria and artifact fields. Use `scripts/throughput_screen.py` for repeatable payload, encoding, protocol, retry, and utilization headroom screening.

## Compare structures

Evaluate single MCU, MCU plus companion devices, MPU, FPGA/CPLD, SoC, specialty controller, and multiple controllers only where credible. Compare deterministic latency and parallelism, CPU/DSP/accelerator capacity, memory bandwidth, peripherals and DMA, exact package pin mux, OS/RTOS and driver needs, power/thermal/board cost, external support, toolchain/debug, documentation/errata, security maintenance, lifecycle, supply, and migration.

Clock rate is not a sufficient performance measure. Include protocol overhead, data movement, interrupt load, worst-case concurrency, and memory contention.

## Screen the actual package

For dense packages, fast edges, mixed quiet/noisy functions, or high concurrent activity, read [references/package-feasibility.md](references/package-feasibility.md). Check exact package/revision pin mapping, power/ground and return adjacency, bank rails and supported simultaneous activity, model completeness, escape/stack-up feasibility, and assembly/thermal evidence. Neither ball count nor device brand ranks electrical suitability.

Define a test combining realistic core, parallel-I/O, and serial activity with a quiet victim or sensitive rail where applicable. Preserve unsupported package behavior as a risk and vendor question; footprint/3D availability does not close electrical model readiness.

## Produce artifacts

Create or update `embedded-design/system-architecture.yaml` with stable IDs for blocks, controllers, peripherals, buses, memory, clocks, and power states. Also provide:

- a candidate comparison and rejection rationale;
- pin/peripheral/DMA allocation for the exact package;
- throughput, latency, operations, memory, and power headroom;
- external support, programming, debug, boot, and test requirements;
- unresolved datasheet, errata, toolchain, and supply questions;
- verification actions and downstream interface, power, PCB, and firmware dependencies.

## Guardrails

- Verify production part number, package, pin mux, electrical limits, errata, lifecycle, and tool support using current primary sources.
- Treat distributor stock as availability evidence, not lifecycle assurance.
- Preserve explicit margin; do not oversize silently.
- Prefer a family migration path when it materially reduces risk.
- Do not claim that a high-level block diagram proves pin, bandwidth, timing, power, or software feasibility.
- Do not edit KiCad files unless the user requests implementation; hand confirmed constraints to the relevant KiCad skill.
