# Mixed-signal and sensor guide

Paraphrased from Twomey, printed pp. 245-262 and 299-338.

## Sensor selection

Evaluate range, sensitivity, offset, linearity, repeatability, hysteresis, noise, drift, temperature, aging, durability, response time, cross-sensitivity, media/environment, mechanics, excitation, calibration, and availability.

Contactless optical or Hall sensing can improve reliability over mechanical switches when alignment, contamination, magnetic environment, and hysteresis margins are addressed. Encoders need absolute/incremental choice, resolution, index/reference, speed, direction, alignment, and missed-edge handling.

## ADC review

Input/common-mode range, source impedance and acquisition time, protection, resolution/ENOB, INL/DNL, offset/gain, noise, reference, aperture/jitter, sample rate, multiplexing, latency, interface, calibration, startup, and fault overdrive.

## DAC/PWM review

Range/load, resolution, monotonicity, INL/DNL, offset/gain, reference, noise, glitch, settling/update, output drive, reconstruction filter, startup. PWM additionally needs carrier, timer resolution, filter attenuation/ripple, load, and update latency.

## Calibration

Choose factory, field, one-point, two-point, multipoint, or lookup calibration. Define standards/fixtures, temperature, warm-up, coefficient fit, storage precision, version, CRC/integrity, traceability, replacement, recalibration, and behavior when calibration is missing or invalid.

## Sensor-specific prompts

- Current: shunt/Kelvin, Hall, magnetic, or isolated method; loss, common mode, isolation, range, bandwidth, fault energy.
- Voltage: divider/loading, input impedance, overvoltage, common mode, filter, ADC range, leakage, calibration.
- Temperature: IC, RTD, diode, thermistor, or thermocouple; range, placement, self-heating, leads, response; thermocouples need cold-junction compensation.
- Strain: bridge excitation/balance, instrumentation gain, leads, shielding, temperature compensation, mechanics, calibration.
- Microphone/audio: transducer/bias, acoustics, gain, bandwidth, noise, dynamic range, ADC/interface, interference.
- Imaging/touch: optics or electrode geometry, frame/scan rate, interface bandwidth, processing, environment, grounding/shielding, calibration, UI behavior.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
chains:
  - id: chain_id
    direction: sense | output
    physical_quantity: ""
    range: {}
    accuracy_requirement: {}
    bandwidth_hz: 0
    blocks: []
    error_budget: []
    noise_budget: []
    sampling_and_filtering: {}
    protection_and_cable: {}
    calibration: {}
    pcb_constraints: []
    verification: []
assumptions: []
open_questions: []
verification_required: []
```
