# Digital control guide

Paraphrased from Twomey, printed pp. 339-406.

## Complete loop record

Include setpoint, summing/error, controller, converter, drive, actuator, plant, sensor, ADC, filters, disturbances, saturation, delays, and safety monitor. Specify rise time, settling, overshoot, ringing, steady-state error, disturbance rejection, noise sensitivity, and safe-state behavior.

## Delay and sampling

Fixed delay contributes phase lag proportional to frequency. Count ADC acquisition/conversion, sample alignment, DMA/interrupt, scheduling, computation, communication, DAC/PWM update, zero-order hold, driver, and actuator delay. Nyquist is only an alias boundary, not a sufficient control-rate rule.

Separate sample and output-update clocks when doing so measurably reduces effective delay or jitter. State clock source, synchronization, missed-sample policy, and worst-case timing.

## Converter and numeric range

Translate ADC/DAC LSB, noise, offset, gain, INL/DNL, settling, reference, and range into controlled-variable or actuator units. Define fixed/floating-point scale, accumulator range, overflow/saturation, rounding, coefficient precision, initialization, and update atomicity.

## PID implementation

- Proportional: immediate error response; high gain can increase overshoot/noise/stability risk.
- Integral: removes steady-state error but adds lag and windup risk.
- Derivative: adds anticipatory damping but amplifies noise and needs filtering.

State whether derivative acts on error or measurement, whether proportional acts on error or measurement, and the exact discrete form. Implement conditional integration, clamping, or back-calculation for anti-windup. Define output and slew limits and bumpless mode/setpoint changes.

## Robustness tests

Vary plant gain/time constants/delay, load, friction/dead zone/backlash, supply, temperature, sensor noise/offset, actuator limit, sample jitter, missing data, and component tolerance. Test startup, shutdown, mode transfer, setpoint, disturbance, saturation/recovery, sensor/actuator fault, and watchdog/reset.

## Trajectory control

Define position, velocity, acceleration, jerk, timing, physical limits, following error, homing/reference, stop behavior, and replanning. A motion profile must remain feasible for actuator torque/current and plant load.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
loops: []
sequence_modes: []
plant_models: []
timing_budget: []
converter_requirements: []
controller_implementations: []
tuning_records: []
trajectories: []
safety_and_faults: []
assumptions: []
open_questions: []
verification_required: []
```
