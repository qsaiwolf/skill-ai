# Model-readiness gate

Before quantitative conclusions, create a manifest with file identity/hash, supplier/revision, exact device/package/construction, operating conditions, format/version, supported analysis, tool/version compatibility, provenance/license, missing dependencies, and validation evidence.

## Buffer and receiver models

- Check pin and model selection, voltage/temperature/process corners, drive/slew settings, package parasitics, clamp/termination/bias behavior, and whether the model represents the selected silicon mode.
- Determine which effects are modeled: power-aware switching, supply-induced jitter, simultaneous switching, receiver threshold, equalization, or CDR. Do not infer an effect from the file extension alone.
- For IBIS-AMI, check executable/platform compatibility, parameter definitions, legal settings, initialization versus time-domain capability, and receiver/CDR assumptions. A model that runs is not automatically appropriate to the required analysis.
- Document package inclusion boundaries to avoid missing or double-counting package sections in buffer, interconnect, and separate package models.

## S-parameter/interconnect models

- Use `$s-parameter-network-auditor` when it is installed and the network artifact itself is material. Link its audit ID/hash here; channel acceptance remains in this skill. If unavailable, retain the following intake as a bounded local audit.
- Parse format/version, port count, frequency units, RI/MA/DB representation, angle units, reference impedance, matrix ordering, and single-ended/mixed-mode conventions using the applicable format specification and compatible tools.
- Resolve physical pin-to-port mapping, return/reference definition, polarity, direction and reference planes with supplier evidence. Never guess port order from a plausible-looking curve.
- Check frequency spacing/range, low-frequency/DC handling and extrapolation, causality, passivity where physically applicable, and reciprocity where expected. State test method/tolerance. Do not “repair” model data silently.
- Inspect fixture/de-embedding boundaries, unused-port termination, connector mating/launch construction, via span/stub, geometry, material and copper assumptions, and neighboring aggressors.
- A passive linear network omits nonlinear transmitter/receiver behavior unless modeled separately. Adequate bandwidth depends on edges and the intended analysis, not just Nyquist frequency.
- Passivity, reciprocity and causality are distinct properties with distinct applicability. Passive does not imply reciprocal. Never promote a simple magnitude or column-power check to a general passivity proof.

## Disposition

Classify each model as ready for a named analysis, usable with bounded assumptions, or blocked. For a critical unknown mapping, unsupported receiver behavior, inadequate bandwidth, or missing corner, explain which quantitative conclusion cannot be made and request the exact evidence. Other valid inspection/planning work can continue.

Do not fabricate an IBIS/AMI model from a footprint or substitute an unrelated vendor model as if it were the selected component. A provisional surrogate requires explicit scope, limitations, and a sensitivity study; it cannot close the production acceptance gate.

## Sources

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), virtual prototyping and high-speed channel discussions, qualified by current model specifications. See [official IBIS specifications](https://ibis.org/ver8.0/) and [IBIS interconnect/Touchstone resources](https://ibis.org/interconnect_wip/index.htm). Use the version and features actually supported by the provided model and solver, not a requirement to use the newest format.
