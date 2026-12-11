# Frequency-to-time conditioning

## Intake before transformation

Define the requested observable: impulse, step, TDR impedance, TDT response, gating result or channel stimulus response. Record the desired time/spatial resolution and time window, port/reference convention, propagation velocity if converting time to distance, and acceptance criterion.

Audit:

- low-frequency/DC coverage and whether DC behavior is physically known;
- upper frequency and transition band relative to needed resolution;
- frequency spacing, gaps and whether resampling is justified;
- complex phase continuity, reference-plane delay and any phase unwrap;
- passivity/causality evidence appropriate to the use;
- fixture/de-embedding state and noise floor.

For a uniformly spaced low-pass spectrum, `1/delta_f` is a nominal periodic time window and `1/(2*f_max)` is a nominal sample interval. These are transform-grid relationships, not guaranteed instrument or spatial resolution. Windowing, missing DC, extrapolation and propagation velocity determine the useful answer.

## Transformation record

Preserve input hash, selected ports, interpolation grid, DC value/source, high-frequency extension, window type/parameters, delay/reference-plane shift, transform normalization, gating and output hash. Keep the unmodified source and a reversible transformation log.

Never silently synthesize DC, mirror data, extrapolate, smooth, enforce passivity or gate away a feature. Compare multiple defensible conditioning choices when the conclusion is sensitive.

## TDR/TDT interpretation

TDR impedance conversion depends on the incident waveform, port reference and calibration. Effective edge time includes source, fixture, instrument and processing bandwidth. Convert feature time to distance only with the correct one-way/round-trip convention and propagation velocity for that mode and structure.

Use geometry or controlled variants to identify a discontinuity. A plateau or peak is not self-labeling, and a reference-plane shift can relocate every feature.

## Eye and BER handoff

A transformed impulse may feed a channel simulation only when endpoint models, stimulus/pattern, noise/jitter, receiver/CDR/equalization and criteria are defined. A finite deterministic eye supports only that run. It does not establish an arbitrary BER without a compatible statistical or measured-error method and confidence statement.
