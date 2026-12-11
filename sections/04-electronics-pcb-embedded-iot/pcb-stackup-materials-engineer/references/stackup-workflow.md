# Construction and tolerance workflow

## Evidence to request

Collect mechanical thickness limits and their measurement basis; layer count and routing density; controlled-impedance targets and tolerances; interface edge, insertion-loss and skew budgets; PDN needs; assembly/rework temperatures and cycles; environment and reliability objectives; hole/via types; fabrication site and process; cost/volume constraints. Do not demand an expensive stack-up for a low-risk board without a mechanism.

Ask the fabricator for the proposed pressed construction rather than assembling nominal catalog thicknesses into a purchase specification. Clarify whether a core thickness includes copper, whether copper values are starting or finished, and whether overall thickness includes mask and finish. Use one non-overlapping thickness accounting convention.

## Layer and transition record

For every layer identify role, adjacent dielectric IDs, copper thickness range, reference planes, critical nets, and copper-density constraints. For every critical transition identify source/destination layers, signal via span, reference change, nearby return connection, unused stub, antipad, and model/measurement evidence. A signal's nearest geometric plane is not necessarily a continuous usable reference.

Check BGA escape feasibility and residual copper webs between adjacent antipads. More plane clearance may reduce via capacitance while damaging power distribution or return continuity. Treat that tradeoff jointly; do not optimize a via in isolation.

## Corners, not a single nominal answer

- Sweep finished conductor width/thickness, dielectric thickness and relevant material properties across agreed tolerances. Include etch shape, solder mask, roughness, weave, temperature/moisture, and process correlations when they affect the question.
- State whether the corner model is a conservative interval envelope, independent statistical distribution, or measured correlated process. Do not claim yield from interval arithmetic.
- Keep impedance extraction conditions separate from channel insertion loss, delay, differential skew, crosstalk, and mode conversion. Nominal impedance compliance does not prove those budgets.
- For distributed models record per-unit-length R/L/G/C units, reference structure, extraction method, frequency dependence, and phasor/time convention. Require both `R << omega L` and `G << omega C` before using low-loss identities.
- Decompose conductor, dielectric, roughness, and discontinuity loss. If fitting coupon data, limit free parameters and preserve independent validation data so an effective Dk/Df does not hide unrelated model error.
- Evaluate actual via drilling/plating spans and the fabricator's definition of aspect ratio. Finished hole and tool diameter are not interchangeable. Microvia reliability depends on the specific stack, interface, process, and qualification, not merely a ratio.
- Do not infer thermal/process suitability from Tg alone. Consider expansion, decomposition/delamination behavior, moisture, copper adhesion, CAF risk, assembly cycles, and the supplier's supported process.

## Release and change control

Record supplier/site, drawing and stack-up revision, approved material constructions, alternatives, controlled tolerances, impedance/coupon methods and measurement reference planes, lot traceability, and approval owner. Coupons should represent the relevant layers, geometries, and processing; ask how their results correlate with the actual board. Define handling of failures and proposed deviations before release.

For every substitution compare construction, electrical properties and methods, foil/roughness, thermal/reliability data, process capability, availability, and cost. Classify it as pending evidence, rejected with reason, or approved for a named revision and conditions. Re-run affected thickness, impedance, channel, PDN, via, assembly, and acceptance checks; preserve historical results but mark their applicability stale.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
updated: YYYY-MM-DD
requirements: []
candidate_constructions: []
layers: [] # stable IDs; role, material ID, non-overlapping min/nom/max thickness
material_evidence: [] # manufacturer, construction, revision, property/method/conditions
reference_transitions: []
thickness_budget: {}
electrical_analyses: [] # tool/version, input hashes, corners, results, limitations
network_audit_ids: [] # coupon/model files and physical port/reference evidence
loss_model_correlation: [] # contributions, fit data/parameters, residual, independent validation
via_and_escape_checks: []
substitutions: []
fabricator_agreement: {} # site, process, revision, scope, approval evidence
coupon_and_acceptance_requirements: []
assumptions: []
open_questions: []
verification_required: []
```

Use stable record and dependency IDs. Each material conclusion needs status (`confirmed`, `assumed`, `unresolved`, or `blocked`), source, conditions, margin/rationale, and verification. Distinguish calculated, supplier-approved, and measured evidence.

## Basis

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), stack-up/materials, fabrication, and pad-stack discussions; not a reproduction of its tables or fabrication template. Current process capability must come from the chosen supplier. See also [IPC's microvia reliability warning](https://www.electronics.org/news-release/ipc-issues-electronics-industry-warning-printed-board-microvia-reliability-high) for the importance of construction/process-specific qualification, not a universal prohibition.
