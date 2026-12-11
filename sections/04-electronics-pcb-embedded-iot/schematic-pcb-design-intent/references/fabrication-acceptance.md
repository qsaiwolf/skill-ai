# Original fabrication acceptance framework

This is a requirements/evidence framework, not a production specification, copied book template, or statement of IPC compliance. Resolve applicable standards/editions, classes, methods, limits and sampling with the product owner and qualified supplier before release. Original synthesis informed by Ritchey, *Right the First Time*, Volume 2 (2007), fabrication and board-test discussions.

## Release baseline

Identify product/PCB revision, approved fabricator site and process, stack-up/construction/material IDs and authorized substitutes, controlled drawing, copper/drill/mask/finish definitions, netlist source, assembly variants/DNP, impedance/critical features, inspection/test requirements, deviation authority, and file hashes. State which document wins a conflict; escalate contradictions instead of silently choosing.

## Acceptance matrix

| Requirement | Evidence and method to define | Owner/disposition |
| --- | --- | --- |
| Connectivity | Independent design-derived netlist versus fabrication interpretation; actual board electrical-test method and coverage | Engineering resolves mismatches before fabrication/release |
| Geometry | Outline/datums, drill/slot/registration, land/annular ring, mask, copper and critical dimensions | Agreed tolerances, inspection method and nonconformance handling |
| Construction | Exact materials, cured dielectric/finished copper, plating, fill/cap, surface finish and process | Supplier records and appropriate cross-section/inspection evidence |
| Impedance/channel features | Representative coupon and/or board geometry, layer/reference plane, calibrated method, uncertainty and limits | Correlation to actual product geometry; failures require disposition |
| Reliability/assembly | Product-relevant thermal, moisture, via/interconnect and process qualification evidence | Qualified process/site and representative test rationale |
| Traceability | Lot/panel/board identity, coupons, material/process records and test reports | Retention and first-article/incoming gate owner |

Do not generate both the reference netlist and comparison solely from the same final CAM interpretation: that can miss a shared transcription error. Identify the independent design source and revision. Passing a bare-board connectivity test does not establish functional timing, impedance or assembled performance.

## Coupons, tests and first article

For every coupon or special test, specify purpose, geometry/layers, location/representation, process history, method, reference planes, calibration, uncertainty, limits, sample rationale, reporting/raw-data requirements and failure disposition. An easy-to-measure coupon that does not represent the relevant construction may not answer the design question. Avoid prescribing a universal sampling plan or stress profile.

First article should resolve construction and critical-feature evidence before unqualified volume release. Link actual incoming inspection, electrical/impedance test reports, representative assembly/reliability results and unresolved deviations to the release decision. A functional prototype and a supplier capability sheet are useful but insufficient substitutes for the agreed evidence.

## Controlled deviations and handling

Request documented engineering approval for material/foil changes, stack-up or plating changes, drill/backdrill changes, pad/antipad edits, trace/plane modifications, netlist repairs, or other CAM deviations. Record before/after geometry, reason, affected requirements, analysis/test impact, authorized scope and approval identity. Preserve original files; a review skill does not authorize CAM edits or supplier acceptance.

Define permissible repairs/rework, marking and records; treatment of rejected boards or panel X-outs; restrictions on substitutions; packaging, moisture/contamination control, storage/shelf-life and handling; and change notification. An X-out must not silently enter assembly placement data as a usable board. Apply agreed material/finish/process requirements, not historical defaults.

## Artifact additions

In `pcb-design-intent.yaml` add `fabrication_acceptance` with requirement IDs, source/edition, method, limits/units, sampling rationale, evidence owner, deliverable, status and disposition. Add `release_manifest`, `cam_deviations`, `first_article_evidence`, and `handling_requirements` where relevant. Link product-readiness gates to these technical records instead of creating a second conflicting acceptance specification.
