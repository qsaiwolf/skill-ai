# Analysis, correlation, and acceptance

## Baseline and run matrix

Assign a stable run ID to each topology/model/configuration revision. Record the tool/version, input hashes, stack-up and route revision, endpoint modes, corners, stimulus/pattern and duration or statistical assumptions, aggressor activity, observation plane, receiver/CDR/EQ, acceptance source, result files, and limitations. Label planned runs as planned, not simulated.

Start with a baseline that answers one question. Compare controlled variants such as stub removal, return geometry, spacing, connector choice, termination, or equalization. Explain mechanisms before combining changes. A beneficial change in one metric can worsen another: tightening a pair changes impedance/coupling and may require different width; backdrilling trades stub reduction against process tolerances; EQ can alter noise and jitter sensitivity.

Escalate by electrical risk, not a universal data-rate threshold. A short edge on a low-rate signal can excite discontinuities. Conversely, do not require full serial-link simulation for every slow, short, well-bounded link.

## Delay and differential behavior

Use electrical delay, including package and material differences, rather than length alone. Track signed P-minus-N delay through meaningful matched path segments and cumulative checkpoints. Opposite local errors may cancel at the receiver while leaving local imbalance and mode conversion. End-point compensation therefore does not prove a well-balanced path. Check coupling, transitions, discontinuities and the receiver's allowed skew; no universal matching tolerance is supplied here.

For each AC-coupling capacitor identify who requires it, bias/common-mode behavior, location constraints, channel/package model inclusion, value/tolerance/parasitics, low-frequency droop/baseline wander and startup behavior where relevant. No generic capacitor value overrides the actual PHY guidance.

## Eye, timing, jitter, and BER claims

Name the measurement plane and whether the eye is before or after receiver processing. Distinguish raw waveform eye, recovered-clock eye, statistical eye, bathtub/BER estimate, and measured error count. Record the mask/timing/voltage criteria, source revision, pattern, bandwidth, acquisition length, noise/jitter model, equalization settings, and statistical confidence or exclusions.

Do not mix jitter metrics or add quantities with incompatible probability/confidence definitions. A visible eye opening without the required receiver behavior and acceptance criterion remains an observation, not a pass. A short zero-error observation cannot by itself establish very low BER. Missing criteria block acceptance, not descriptive analysis.

## Network energy and time-domain evidence

For a notch or unexpected insertion loss, compare input reflection, intended forward transmission, coupling to other accessible ports, differential/common conversion and plausible dissipation using the same port normalization. Low `S21` alone does not distinguish those mechanisms. Preserve the port map and audit ID; do not infer reciprocity from passivity or label signed log magnitude as conventional positive loss without conversion.

Before inverse transforms record frequency grid, DC/low-frequency treatment, high-frequency extension, interpolation, window, reference-plane/delay shift and transform normalization. Effective TDR/TDT resolution includes source, fixture, instrument and processing bandwidth. Translate time to distance only with the declared propagation mode and one-way/round-trip convention.

## Correlation plan

1. Match hardware revision, assembly/population, operating mode, temperature/supply, and firmware workload to the simulation.
2. Define calibration/reference planes, fixtures, probe type/loading and access, instrument bandwidth, and termination. Save raw complex data/waveforms and setup/configuration before processing.
3. Use TDR for location-dependent impedance/discontinuity questions, VNA for the characterized frequency-domain network, and receiver/waveform/error measurements for the relevant functional criterion. None substitutes for all the others.
4. Document de-embedding method and validation, including reference-plane movement and usable bandwidth. Compare like planes and quantities.
5. Explain discrepancies through setup uncertainty, fixture/probe loading, geometry/material differences, model scope, or operating conditions; do not tune hidden parameters merely to force agreement.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
updated: YYYY-MM-DD
channels:
  - id: channel_id
    interface_id: interface_id
    requirement_ids: []
    status: unresolved # confirmed/assumed/unresolved/blocked
    acceptance_criteria: [] # source, observation plane, units, method, confidence
    network_audit_ids: [] # immutable network-model audit records/hashes
    model_manifest: [] # identity, revision/hash, scope, mapping, readiness, limitations
    topology: []
    delay_and_skew_budget: {}
    run_matrix: []
    results: [] # actual evidence only; result status and applicability kept separate
    measurement_correlation: []
    implementation_constraints: []
    dependencies: []
assumptions: []
open_questions: []
verification_required: []
```

Each result records method, conditions, margin, evidence location, and `validity: current | stale | superseded`. Preserve historical results when upstream changes require revalidation. Require current post-route geometry and released construction before applying earlier results to a manufactured revision.

## Primary references

- [TI high-speed layout guidelines](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf): local matching, reference transitions and via-stub mechanisms; numerical rules are device/interface-specific.
- [Tektronix ABCs of Probes](https://www.tek.com/en/documents/whitepaper/abcs-probes-primer): probe bandwidth and loading must be part of waveform evidence.

Verify current device/protocol criteria independently for each live design; this reference does not contain universal compliance masks or BER limits.
