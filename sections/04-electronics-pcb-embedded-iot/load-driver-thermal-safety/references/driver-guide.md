# Driver, load, and thermal guide

Paraphrased from Twomey, printed pp. 263-297, with power, EMC, sensing, control, and PCB constraints.

## Power-stage review

Record supply, topology, load, control source, isolation, switching rate/duty, device voltage/current/SOA, gate/base drive, conduction/switching loss, package/thermal path, clamp/recirculation, sensing, protection, diagnostics, startup/reset/shutdown, and test points.

## Load-specific prompts

- LED: current regulation, forward-voltage range/temperature, driver/GPIO limit, duty/multiplexing, brightness, thermal, open/short.
- Relay: coil pickup/dropout, flyback/release time, contact load type, arc/snubber, minimum current, isolation, bounce, life.
- Solenoid: force/travel, coil resistance versus heat, inrush/hold PWM, clamp/release, jam, duty, temperature.
- Brushed motor: startup/stall, suppression, direction/brake/coast, commutation wear, current sense, gearing/load, jam/end stop.
- BLDC: phase voltage/current, commutation and position sensing, gate driver, dead time, current control, startup, regeneration, fault response.
- Stepper: phase current regulation, microstepping, supply, acceleration, resonance/settling, homing, missed steps, thermal.
- Voice coil: bidirectional current, force/travel, feedback, damping, end limits, magnet/coil heat.
- Heater: resistance tolerance, inrush, switching, temperature sensing, runaway cutoff, thermal fuse, insulation.
- Audio: load impedance, class/topology, output filter, noise/distortion, pop/click, EMI, efficiency, thermal.

## Fault matrix

At minimum consider command stuck on/off, MCU reset, gate-driver UVLO, MOSFET short/open, bridge shoot-through, load open/short, wiring reversal, current-sense fault, position/temperature sensor fault, jam/stall, supply transient, overtemperature, and communication loss. Specify detection, independent protection, safe state, latching/retry, diagnostics, and verification.

## Thermal model

State ambient, airflow, board orientation, copper area/layers, vias, interface/heatsink, neighboring heat, duty, transient duration, and thermal resistance source. Check silicon junction and nearby component/PCB/enclosure limits. Confirm by thermocouple or calibrated thermal imaging under worst credible conditions.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
loads: []
driver_stages: []
control_and_gate_timing: []
sensing: []
loss_and_thermal_cases: []
fault_matrix: []
pcb_constraints: []
assumptions: []
open_questions: []
verification_required: []
```
