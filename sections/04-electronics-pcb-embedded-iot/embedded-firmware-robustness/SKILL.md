---
name: embedded-firmware-robustness
description: Review or design hardware-facing embedded firmware for safe initialization, peripheral configuration, device drivers, input validation, timeouts, reset recovery, watchdogs, multicontroller coordination, and fault injection. Use for firmware-hardware robustness; not for generic application code style or control-loop tuning.
---

# Embedded Firmware Robustness

Treat firmware as part of the electronic system's timing, fault containment, calibration, diagnostics, and recovery design. Inspect code and hardware evidence before recommending changes.

## Establish hardware contracts

Capture reset and boot states, pin mux and electrical configuration, clocks, ADC/reference, timers/PWM, DMA, interrupts, external device startup, actuator safe states, brownout, watchdog resources, communication links, and power modes.

Read [references/firmware-guide.md](references/firmware-guide.md) for driver, input, watchdog, and multicontroller checklists.

## Review initialization and drivers

- Configure clocks, pins, direction, pulls, drive strength, slew, open-drain, interrupts, converters, timers, DMA, and peripherals explicitly.
- Ensure hazardous or high-energy outputs stay safe before and during initialization and reset.
- Define driver initialization, configuration, transactions, concurrency/ownership, timeout, cancellation, validation, retry limits, error/status, reset/recovery, diagnostics, power management, and test hooks.
- Separate generic behavior from target-specific registers and bus mechanics.

## Defend against the physical world

Reject impossible sensor values and preserve validity separately from numeric value. Clamp physical bounds only when clamping is the required policy. Rate-limit, filter, debounce, or time-qualify noisy and human inputs while preserving latency requirements. Define behavior for stale, missing, inconsistent, or out-of-order data.

Periodically verify or restore critical peripheral configuration where transients can corrupt state. Recovery must not erase evidence needed to diagnose the fault.

## Watchdogs and distributed controllers

Use layered hardware/software watchdogs with independent timing, meaningful task and progress health, captured reset cause, safe output state, bounded restart, and escalation. Never feed a watchdog simply because one loop still runs.

For multicontroller systems define ownership, protocol/version, sequence/order, synchronization, heartbeats, timeouts, retries, duplicate handling, reset/rejoin, update compatibility, degraded mode, and split-brain/fault isolation.

## Make hardware stress reproducible

For PDN, package or EMC validation, define bounded deterministic workloads with configuration/revision, activity masks, core/memory and I/O combinations, steady load and load-release transitions, timestamps/trigger markers, rail/temperature/error/reset counters, and stop limits. Include quiet-victim observation where relevant. Preserve watchdogs, safe outputs and independent protection; stress mode must not bypass hazards or silently become production behavior. See the stress record in the reference.

## Outputs

Create or update `embedded-design/firmware-robustness.yaml`. Provide initialization audit, driver contracts, input conditioning/validity rules, timeout/retry/recovery matrix, watchdog design, multicontroller behavior, diagnostics, and hardware-in-loop/fault-injection tests.

## Guardrails

- Firmware is not the sole barrier for hazards needing independent hardware protection.
- Retries and restarts must be bounded and safe.
- Do not change code unless requested; a review request authorizes diagnosis and findings, not implementation.
- Preserve the project's RTOS, language, architecture, and interfaces unless change is in scope and justified.
