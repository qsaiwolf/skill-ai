---
name: load-driver-thermal-safety
description: Design or review embedded power drivers for LEDs, relays, solenoids, heaters, motors, steppers, voice coils, audio, and other loads, including MOSFET choice, gate drive, flyback/clamping, bridges, fault states, and thermal safety. Use for actuator or high-current load stages; not for regulator PDN design.
---

# Load Driver Thermal Safety

Design the complete energy path from command and isolation through the power stage and load to sensing, protection, thermal removal, and safe shutdown.

## Define the load and states

Collect supply min/max/transients, load electrical and mechanical model, continuous/peak/inrush/stall current, stored energy, PWM/frequency/duty, direction/braking, response/release time, isolation, ambient/airflow, enclosure/PCB thermal path, lifetime, and normal/startup/reset/shutdown/open/short/jam/overtemperature behavior.

Read [references/driver-guide.md](references/driver-guide.md). Use `scripts/driver_screen.py` for first-pass MOSFET loss/temperature and inductive energy/decay calculations.

## Select and verify the stage

- Choose low-side, high-side, half-bridge, H-bridge, isolated, or integrated driver from load reference and required modes.
- Verify semiconductor voltage/current, transient stress, SOA, RDS(on) at actual gate voltage and temperature, gate charge, threshold versus full enhancement, diode/recovery, leakage, switching frequency, package, and sourcing.
- Define gate/base voltage, current, slew, dead time, pull state, interlock, level shifting, and behavior before firmware initialization.
- Calculate conduction, switching, drive, diode, shunt, and load losses under worst conditions and the complete junction-to-ambient thermal path.
- Inspect prototype waveforms and temperatures; calculation alone is not final verification.

## Handle load physics and faults

Inductive loads require a controlled decay path. Clamp voltage trades device stress and EMI against release time. H-bridges require guaranteed break-before-make, recirculation modes, shoot-through prevention, current sensing, and safe coast/brake behavior.

Motors need startup/stall and jam analysis, torque-speed-load and gearing, commutation, end limits, no-motion/timeout, current and temperature sensing, loss-of-control response, and hardware shutdown where hazards demand it.

## Outputs

Create or update `embedded-design/loads-and-drivers.yaml` with topology and candidate comparison, device stresses, loss/thermal report, gate/control timing, clamp/snubber behavior, current/position/temperature sensing, fault and safe-state matrix, PCB copper/placement constraints, and bring-up/fault-injection tests.

Use `$digital-control-implementation` for closed-loop dynamics and existing KiCad skills for requested implementation.

## Guardrails

- Never use MOSFET threshold voltage as proof of acceptable drive.
- Never omit stall/jam/short behavior because normal current is modest.
- Firmware must not be the sole hazard barrier when a credible hardware failure can deliver unsafe energy.
- Verify integrated-driver protection assumptions and thermal layout from current primary documents.
