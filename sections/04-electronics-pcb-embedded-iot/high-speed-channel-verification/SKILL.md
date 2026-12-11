---
name: high-speed-channel-verification
description: Plan or perform evidence-based PCB channel verification for fast-edge, loss-limited, connector-rich, tight-margin, or failing digital links using model audits, topology, simulation corners, eye/timing criteria, and measurement correlation. Use for IBIS, IBIS-AMI, Touchstone, via stubs, differential skew, loss, jitter, or BER questions; not for general protocol selection or automatic compliance claims.
---

# High-speed Channel Verification

Verify a specific channel question against a specific acceptance criterion. A simulator screenshot, open eye, or routed length report is not sufficient evidence of link margin.

## Define the experiment

Identify the interface record, generation/mode/encoding, exact transmitter and receiver variants, data/symbol rate, edge behavior, topology, stack-up, package/connector/cable models, supply and temperature corners, supported drive/termination/equalization settings, observation plane, and receiver/CDR behavior. State the criterion, source, and required confidence before choosing a tool.

Read [references/model-readiness.md](references/model-readiness.md) before trusting or running models. Read [references/channel-analysis.md](references/channel-analysis.md) for the run matrix, network-energy interpretation, time-domain conditioning, correlation, and output schema.

## Workflow

1. Audit model identity, licensing/access, revision/hash, electrical scope, units, port mapping/reference impedance, frequency range, package inclusion, and tool compatibility. Preserve unknowns. For Touchstone/VNA artifacts, use `$s-parameter-network-auditor` when available and consume its immutable audit ID; otherwise perform the same bounded intake without implying that companion ran. Electrical buffer/channel models are not CAD symbols, footprints, or 3D models.
2. Assemble the complete relevant path: transmitter/package, escape, transmission lines, vias and stubs, return discontinuities, connectors/cables, coupling, AC-coupling/bias/termination, receiver/package, and operating settings. Avoid double-counting packages or fixture sections.
3. Establish a reproducible baseline. Vary one mechanism at a time to explain sensitivities; then evaluate justified combinations and worst cases. Include fastest edges even on low-bit-rate links.
4. Evaluate total and local differential delay, actual coupling and reference transitions, reflections, loss, crosstalk, modal delay, mode conversion, and supply sensitivity where models support them. Equal end-to-end lengths do not establish local symmetry. For a notch or unexplained loss, account for reflected, intended-transmitted, converted/coupled, and plausibly dissipated energy before assigning a mechanism.
5. Compare results with the defined receiver/protocol criteria using supported CDR/equalization settings and sufficient analysis method/confidence. Keep deterministic eye/mask evidence separate from statistical BER evidence; a finite time-domain eye does not establish an arbitrary BER.
6. Correlate with properly referenced TDR/VNA/waveform measurements when available. Account for fixtures, calibration, de-embedding, probes, uncertainty, reference-plane shifts, transform conditioning, effective edge/time resolution, and differences between modeled and tested hardware.
7. Translate demonstrated limits into implementable constraints. Recheck the actual routed and released revision; pre-layout results do not pass the post-layout channel automatically.

## Helpers and dependencies

`scripts/channel_budget.py` reports UI and signed segment/cumulative P-minus-N delay from user-supplied delays, with optional edge/delay and single-frequency skew/phase screens. Read [references/helper-usage.md](references/helper-usage.md) for its schema and limitations. It uses only Python's standard library; it is not a channel solver, mode-conversion calculator, eye estimator, or BER test.

No simulator, model library, or instrument is bundled. If missing, complete a model-readiness audit, topology, acceptance questions, and executable-by-owner test plan; mark quantitative verification blocked by the specific missing evidence. Use a user-provided compatible tool only within the requested scope. Do not install tools, acquire licensed models, control instruments, or modify designs without authorization.

## Deliverable and boundaries

For artifact work create or update `embedded-design/channel-verification.yaml`; otherwise report findings in the requested format. Include stable interface/requirement IDs, network-audit IDs/hashes where applicable, model manifest, topology and observation planes, run matrix, actual results and margin or explicit gaps, correlation plan/results, critical findings, and resulting constraints.

This skill is independently usable. `$digital-interface-si-planner` may own link requirements, `$pcb-stackup-materials-engineer` construction evidence, and `$schematic-pcb-design-intent` implementation constraints when available. Preserve those IDs rather than creating conflicting requirements. Do not declare protocol compliance or measured performance from screening calculations or unexecuted plans.
