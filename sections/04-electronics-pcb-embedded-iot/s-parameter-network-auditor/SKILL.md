---
name: s-parameter-network-auditor
description: Audit and interpret Touchstone files, VNA exports, S-parameter networks, mixed-mode mappings, and frequency-to-time handoffs. Use when network-artifact integrity, ports, references, bandwidth, reciprocity expectations, or conditioning must be established before channel or PDN acceptance; not for protocol compliance, field extraction, or instrument control.
---

# S-parameter Network Auditor

Turn a network file into a traceable, bounded engineering artifact. A plausible plot or successfully imported file does not establish correct port order, reference planes, model scope, or suitability for the intended analysis.

## Establish the artifact contract

Collect the source/revision and immutable hash, file and parameter versions, physical port names/directions/polarities/pairs, reference planes and impedances, fixture/de-embedding state, bias/temperature/power/construction state, expected network properties, intended use and required frequency/time resolution.

Read [references/touchstone-intake.md](references/touchstone-intake.md) before parsing or accepting a Touchstone artifact. For physical interpretation, loss/notch attribution, reciprocity or mixed-mode questions read [references/network-interpretation.md](references/network-interpretation.md). For inverse transforms, TDR/TDT or eye handoffs read [references/time-domain-conditioning.md](references/time-domain-conditioning.md).

## Workflow

1. Preserve the source file and calculate its hash before transformations.
2. Audit syntax/metadata, port count and map, matrix ordering, units/format, angle convention, reference impedances, frequency grid and declared counts. Stop on ambiguity rather than guessing.
3. Separate applicability of reciprocity, passivity and causality. Passivity does not imply reciprocity; a simple column-power screen does not prove passivity.
4. Inspect complex normalized waves. Distinguish S-parameters from voltage ratios, power ratios, return loss and insertion loss; retain signs and reference conventions.
5. Define single-ended-to-mixed-mode pairing, polarity, ordering and normalization before using `SDD`, `SCC`, `SDC` or `SCD` terms.
6. Diagnose loss or notches using reflection, transmission, coupling to all accessible ports and plausible dissipation. A low `S21` alone does not identify the mechanism.
7. Record every conditioning or transformation, tool/version and output hash. Never silently reorder, renormalize, synthesize DC, enforce passivity or remove fixtures.
8. Hand the audited artifact to the owning domain skill for acceptance. Network integrity is not protocol, PDN, EMC or fabrication signoff.

## Bundled helper and dependencies

Run `scripts/touchstone_audit.py` for deterministic, read-only intake of its documented Touchstone subset. See [references/touchstone-intake.md](references/touchstone-intake.md) for commands, metadata schema and limits. The helper uses Python 3.10+ standard library only.

No RF package, official conformance checker, simulator, field solver, de-embedding tool or instrument driver is bundled. Owner-provided TSCHK2 or engineering-tool output can strengthen evidence when its version and invocation are recorded. Missing capabilities remain explicit gaps; do not install software, control instruments or alter source data without authorization.

## Outputs and boundary

For artifact work create or update `embedded-design/network-models.yaml` and `embedded-design/network-audits/<id>.md`. Include source hash, physical port map, references, operating state, transformations, audit findings, blockers, consumers and validity. Preserve old revisions and mark their applicability stale when inputs change.

Use `$high-speed-channel-verification` for protocol/channel acceptance, `$power-tree-pdn-reviewer` for rail impedance and transient acceptance, `$pcb-stackup-materials-engineer` for construction/coupon correlation, and `$emc-esd-design-reviewer` for common-mode/emissions implications when available. This skill may prepare evidence for those workflows but must not claim that they ran.
