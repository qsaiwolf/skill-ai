# Suite artifact contract

Use this contract when coordinating more than one embedded-electronics specialist.

## Canonical directory

```text
embedded-design/
  product-context.yaml
  system-architecture.yaml
  interfaces.yaml
  pcb-stackup.yaml
  network-models.yaml
  network-audits/
  channel-verification.yaml
  power-tree.yaml
  battery-system.yaml
  mixed-signal-chains.yaml
  loads-and-drivers.yaml
  control-loops.yaml
  emc-esd.yaml
  pcb-design-intent.yaml
  firmware-robustness.yaml
  compliance-risk.yaml
  product-readiness.yaml
  verification-matrix.yaml
  decisions.md
```

Create only relevant files. Preserve existing user fields and unrelated edits.

## Shared record fields

- `id`: stable snake-case identifier, never a display label alone.
- `status`: `confirmed`, `assumed`, `unresolved`, or `blocked`.
- `source`: exact evidence, including revision/date/page where available.
- `conditions`: operating state and min/typ/max context.
- `margin`: numeric margin with units or a decision rationale.
- `dependencies`: stable IDs of upstream records.
- `owner_artifact`: implementation owner.
- `verification`: method, conditions, acceptance criteria, and status.
- `validity`: `current`, `stale`, or `superseded`; applicability of evidence, separate from its historical test outcome.

## Required top-level sections

Each domain YAML should contain:

```yaml
schema_version: 1
project: project_identifier
updated: YYYY-MM-DD
assumptions: []
open_questions: []
verification_required: []
records: []
```

Specialist-specific arrays may replace `records` when clearer, such as `rails`, `interfaces`, or `loops`, but shared evidence fields still apply.

## Verification matrix

```yaml
- id: verify_unique_id
  requirement_ids: []
  domain_record_ids: []
  owner_artifact: test
  method: calculation | simulation | inspection | bench | compliance_test
  setup: ""
  conditions: []
  acceptance: []
  evidence: []
  status: planned | ready | passed | failed | waived
  validity: current | stale | superseded
  input_revisions: [] # artifact/model hashes, hardware/firmware revision, tool/version
  revalidation_required: []
```

Do not mark `passed` without actual evidence. A proposed calculation or test plan is `planned`.

## Conflict handling

When artifacts disagree, record the conflicting IDs and sources, affected downstream artifacts, conflict type, decision owner, and verification needed. Do not silently choose one.

## Evidence hierarchy

Prefer, as appropriate to the claim:

1. user-approved requirement or applicable current standard;
2. exact current component/fabricator/vendor document;
3. measured evidence under relevant conditions;
4. reviewed calculation or simulation with explicit model limits;
5. book-derived or common heuristic labeled `screening_only`.

Never allow a heuristic to override better evidence silently.

## Ownership and change impact

Interface requirements and acceptance sources belong in `interfaces.yaml`; immutable network source identity, physical port/reference mapping, and transformation history belong in `network-models.yaml` plus `network-audits/`; channel model/run/correlation evidence belongs in `channel-verification.yaml`, linked by stable interface, requirement, and network-audit IDs. Construction/material evidence belongs in `pcb-stackup.yaml`; implementation and fabrication acceptance constraints belong in `pcb-design-intent.yaml`. Keep one authoritative requirement or port map and reference it instead of copying divergent definitions.

| Change | Revisit affected evidence |
| --- | --- |
| Material, foil, construction or dielectric thickness | Thickness, impedance/loss/skew, PDN planes, vias, thermal/process and coupons |
| Silicon/package/pinout/model revision | Architecture, escape, SI/channel, power delivery and thermal behavior |
| Placement, routing, reference or termination | Extracted channel, current loops, coupling, PDN, EMC and physical constraints |
| Network file, port map, reference plane, renormalization or de-embedding | Every channel, PDN, stack-up/coupon and EMC result consuming that audit ID |
| Firmware activity, drive/slew, rail or power-state settings | Timing, simultaneous switching, load steps, thermal, EMC and recovery tests |
| Supplier site/process, CAM or fabrication deviation | Connectivity/geometry, acceptance tests, traceability and reliability qualification |

Follow actual dependency IDs; not every change affects every domain. Preserve prior run evidence and outcome but set its applicability to `stale` when the inputs no longer match. Record the change, affected records, decision owner, and required reruns. A waiver needs named authority, scope and residual risk; silence is not a waiver.

## Rule and model records

For a design rule capture mechanism, source, assumptions/applicable range, benefit, side effects, alternatives, implementation owner, and validation. Label screening heuristics explicitly.

For a quantitative model capture exact identity/revision/hash, conditions and corner, represented and omitted behavior, geometry/reference planes, tool/version and compatibility, run configuration, raw result location, and uncertainty. A CAD symbol or footprint is not an electrical model. Missing tools/models allow planning and inspection, not invented simulation results.
