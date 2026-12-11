---
name: digital-control-implementation
description: Design or review sampled-data feedback and sequence control, including plant/loop models, stability and delay budgets, ADC/DAC requirements, P/PI/PID implementation, saturation and anti-windup, tuning, robustness, and motion trajectories. Use for embedded control-loop design; not for simple open-loop driver selection.
---

# Digital Control Implementation

Turn a physical performance goal into an implementable and testable sampled controller. Model the full loop, including delays and limits that an ideal block diagram omits.

## Establish the control problem

Collect plant model or measurements, operating range, setpoint and disturbance cases, actuator and sensor dynamics/ranges, desired rise/settling/overshoot/error, safety constraints, saturation, sample/update timing, computation/scheduling, ADC/DAC, quantization, and fault behavior.

Separate sequence logic from feedback regulation, then define their modes, guards, timeouts, interlocks, transitions, and safe states.

Read [references/control-guide.md](references/control-guide.md). Use `scripts/control_screen.py` for repeatable delay-phase, sampling-ratio, and converter-resolution screening.

## Analyze before tuning

- Build the open-loop path through controller, DAC/drive, actuator, plant, sensor, ADC, and filters.
- Include sampling, conversion, computation, transport, scheduling, filtering, and actuation delays.
- Evaluate loop gain, crossover, gain margin, phase margin, disturbance response, and noise sensitivity when a model is available.
- Evaluate plant/load/supply/temperature/aging/tolerance variation, not only nominal behavior.
- Size actuator, converter, and numeric ranges so expected transients do not silently saturate or overflow.

## Implement explicitly

Choose the simplest P, PI, or PID structure that meets requirements. State units and sample time. Define integral initialization and anti-windup, derivative filtering and measurement/setpoint choice, output/rate limits, bumpless mode transfer, missing-sample behavior, numeric format/scaling/rounding, and reset/fault behavior.

Ziegler-Nichols and Chien-Hrones-Reswick rules may provide starting gains only. Bound any plant excitation and validate the result across operating conditions. Adaptive control requires explicit justification and a safe fallback.

## Outputs

Create or update `embedded-design/control-loops.yaml`. Provide loop/mode diagrams, plant evidence, performance and stability budget, total latency, ADC/DAC and sampling requirements, implementation equations, saturation/anti-windup behavior, tuning procedure, trajectory limits where relevant, and simulation/bench/fault tests.

Use `$mixed-signal-sensor-chain-designer` and `$load-driver-thermal-safety` for their domains, and `$embedded-firmware-robustness` for code-level recovery.

## Safety boundary

Do not aggressively tune an unknown physical plant without safe excitation limits, independent shutdown, and operator/equipment protection. A simulated nominal response is not evidence of safe production behavior.
