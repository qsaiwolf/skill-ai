---
name: mixed-signal-sensor-chain-designer
description: Design or review sensor, analog-front-end, reference, ADC, DAC, PWM, and calibration chains from measurand requirements through filtering, protection, error/noise budgets, sampling, placement, and validation. Use for mixed-signal measurement or analog output design; not for purely digital interfaces or closed-loop tuning.
---

# Mixed-Signal Sensor Chain Designer

Work backward from the physical decision or output requirement. Resolution is not accuracy, and a converter is only one term in the chain.

## Define the chain

Capture measurand/output, range including faults, required accuracy and resolution, bandwidth/response, latency, environment, mechanical interface, cable, excitation/load, calibration interval, and downstream use. Classify acquisition as event/interrupt, polling, or streaming.

Read [references/mixed-signal-guide.md](references/mixed-signal-guide.md). Use `scripts/error_budget.py` to combine explicitly classified independent and worst-case error terms.

## Build a common-unit budget

Translate sensor, excitation, bridge/divider/shunt, amplifier, reference, ADC/DAC, quantization, noise, temperature, aging, cable, mechanics, and calibration residual into input-referred and measurand units. Keep offset, gain, nonlinear, random/noise, and drift terms distinct when their mitigation differs.

Verify amplifier common mode, output swing, bias/offset, gain-bandwidth, slew, stability, noise, input protection, source impedance, and ADC acquisition settling over the full valid and fault range.

## Sampling, filtering, and physical implementation

- Set sample rate from signal/control bandwidth, filter transition, settling, latency, noise, and clock jitter, not Nyquist alone.
- Give every ADC input deliberate bandwidth limitation and confirm RC/active-filter source impedance permits acquisition settling.
- For PWM DACs budget timer resolution, carrier, update, filter, load, ripple, and latency.
- Protect every external analog path from ESD/surge and define cable shield/grounding.
- Prefer short differential low-level paths. For long cables, compare local conversion plus robust digital transport.
- Define Kelvin connections, reference routing, guard/shield needs, analog/digital placement, and calibration/test access.

## Outputs

Create or update `embedded-design/mixed-signal-chains.yaml`. Provide block diagram, error/noise budget, filter and sampling design, ADC/DAC/AFE requirements, calibration architecture and data schema, cable/protection strategy, placement/routing constraints, and bench validation.

Use `$digital-control-implementation` when the chain closes a feedback loop, and existing KiCad skills for requested implementation.

## Guardrails

Use current component datasheets and actual operating conditions. Do not infer usable accuracy from bit count. Do not claim a filter works from nominal cutoff alone; verify attenuation, phase/latency, tolerance, noise, drive, and settling.
