# Touchstone intake and helper

## Minimum intake record

Before interpreting curves, record:

- immutable source-file hash, supplier/measurement owner, revision and license/access;
- Touchstone version, parameter type, data representation, angle convention and frequency units;
- port count, exact physical port map, direction, polarity, pair membership and reference plane;
- scalar or per-port reference impedances and any later renormalization;
- matrix format/order, mixed-mode declaration and transformation convention;
- calibration, fixture, de-embedding and unused-port termination state;
- frequency range/grid, DC handling, upper-band sufficiency and intended use;
- bias, temperature, input power, assembly/construction and model-versus-measurement status.

Touchstone angles are degrees. Do not assume generic row-major order: the conventional two-port order is `S11, S21, S12, S22` unless a supported Touchstone 2 declaration states otherwise. Touchstone 2.1 can declare a reference per port. Obtain current format rules from the [official Touchstone specification](https://www.ibis.org/touchstone_ver2.1/touchstone_ver2_1.pdf) and [IBIS interconnect resources](https://ibis.org/interconnect_wip/index.htm).

## Bundled helper

```sh
python3 SKILL_DIR/scripts/touchstone_audit.py connector.s4p --metadata network-metadata.json
```

Replace `SKILL_DIR` with the installed skill directory. The helper reads the source and optional metadata, writes JSON to stdout, and never modifies the network.

Metadata example:

```json
{
  "source": "Supplier model or calibrated measurement identifier",
  "revision": "rev-a",
  "reference_planes": "Connector launch pad interfaces",
  "intended_use": "Differential connector model through 10 GHz",
  "intended_min_hz": 0,
  "intended_max_hz": 10000000000,
  "expected_reciprocal": true,
  "reciprocity_tolerance": 0.001,
  "ports": [
    {"number": 1, "name": "near_p", "pair_id": "lane_0", "polarity": "positive"},
    {"number": 2, "name": "near_n", "pair_id": "lane_0", "polarity": "negative"},
    {"number": 3, "name": "far_p", "pair_id": "lane_0", "polarity": "positive"},
    {"number": 4, "name": "far_n", "pair_id": "lane_0", "polarity": "negative"}
  ]
}
```

`expected_reciprocal` is an engineering expectation, not a property inferred from passivity. When true, `reciprocity_tolerance` is a required linear complex-wave residual. A declared false value means the network may intentionally be nonreciprocal; it is not a failure.

Artifact skeleton:

```yaml
schema_version: 1
project: project_id
updated: YYYY-MM-DD
networks:
  - id: network_id
    status: unresolved
    source: {revision: "", sha256: "", kind: model_or_measurement}
    operating_conditions: {}
    ports: []
    reference_planes: ""
    reference_impedances: []
    frequency_grid: {}
    calibration_and_fixture: {}
    transformations: []
    audit_reports: []
    consumers: []
    validity: current
assumptions: []
open_questions: []
verification_required: []
```

The helper supports a conservative subset:

- Touchstone 1.x `.sNp` and Touchstone 2.x with full S-parameter matrices;
- one through 64 ports; larger networks require an owner-provided RF tool;
- explicit `HZ`, `KHZ`, `MHZ` or `GHZ` option lines;
- `RI`, `MA` and `DB` complex representations;
- conventional column-major network ordering and supported two-port `21_12`/`12_21` declarations;
- scalar or Touchstone 2 per-port real references;
- monotonic frequency/count/grid checks, term extrema and optional reciprocity residuals.

It fails closed on non-S parameters, unsupported matrix formats or keywords, ambiguous port count, missing explicit option/reference data, malformed counts and nonmonotonic frequency. Mixed-mode declarations are reported; they require a `mixed_mode_definition` string in metadata because the helper does not perform or validate the transform.

The output `analysis_readiness` concerns only this intake. It is never protocol compliance, passivity/causality proof, calibration validation or model accuracy.

## Operations deliberately not bundled

- official file-format conformance certification;
- complex reference-impedance renormalization;
- de-embedding or fixture removal;
- passivity testing/enforcement and broadband causality analysis;
- mixed-mode transformation without a validated mapping;
- interpolation, DC synthesis or high-frequency extrapolation;
- inverse transform, field extraction, eye/BER or PDN signoff.

Use the official TSCHK2 checker or owner-provided tools for applicable operations. Record tool/version, settings, input/output hashes and any changed reference plane.
