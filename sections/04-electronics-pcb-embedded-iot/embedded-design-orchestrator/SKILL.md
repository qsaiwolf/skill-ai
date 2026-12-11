---
name: embedded-design-orchestrator
description: Coordinate an end-to-end embedded-electronics design or whole-system review across architecture, interfaces and channel verification, stack-up/materials, power, batteries, EMC/ESD, mixed signal, loads, control, PCB intent, firmware robustness, compliance, and product readiness. Use for multi-domain product design, design readiness, or "what are we missing?" requests; use a specialist skill directly for a focused domain question.
---

# Embedded Design Orchestrator

Turn a product goal or partial design into a coherent set of engineering contracts and verification evidence. Coordinate domain work; do not replace specialist analysis or the existing KiCad authoring/review skills.

## Start by establishing scope

Inspect available requirements, schematics, PCB, BOM, code, mechanical files, datasheets, test results, and prior decision records. Create or update `embedded-design/product-context.yaml` and capture:

- intended function, users, operating environment, markets, lifetime, volume, cost, service model, and unacceptable outcomes;
- system boundary, power sources, sensors, loads, communications, computation, storage, UI, mechanics, test, and external ports;
- confirmed facts, assumptions, unresolved questions, hazards, and required evidence.

Do not ask for every unknown up front. Continue with explicit assumptions unless an answer would materially change safety, architecture, external state, or the requested deliverable.

## Route by actual design risk

Use the smallest relevant set of installed specialists:

- `$embedded-system-architect` for controller, partitioning, throughput, memory, and pin/peripheral feasibility.
- `$digital-interface-si-planner` for digital links, timing, topology, termination, and physical-layer constraints.
- `$high-speed-channel-verification` for model readiness, loss/discontinuity/skew analysis, receiver criteria, and measurement correlation on risk-bearing links.
- `$s-parameter-network-auditor` for Touchstone/VNA artifact integrity, physical port/reference mapping, network-property expectations, and conditioning records before channel, PDN, stack-up, or EMC acceptance.
- `$pcb-stackup-materials-engineer` for exact multilayer constructions, material evidence, tolerance corners, reference transitions, and controlled substitutions.
- `$power-tree-pdn-reviewer` for rails, regulators, sequencing, protection, thermals, and decoupling.
- `$battery-pack-and-runtime-planner` for cells, runtime, pack/BMS, charging, and battery safety.
- `$emc-esd-design-reviewer` for source-path-victim noise analysis, return paths, cables, shields, and port protection.
- `$mixed-signal-sensor-chain-designer` for sensors, AFE, ADC/DAC, filters, error budgets, and calibration.
- `$load-driver-thermal-safety` for switching stages, inductive loads, motors, fault energy, and thermal behavior.
- `$digital-control-implementation` for sampled feedback, stability, PID, saturation, and trajectory design.
- `$schematic-pcb-design-intent` to convert domain decisions into implementation constraints and KiCad handoff.
- `$embedded-firmware-robustness` for initialization, drivers, validation, watchdogs, and multicontroller recovery.
- `$compliance-risk-discovery` for current standards research, classification, risk, and evidence planning.
- `$hardware-product-readiness` for user need, cost, resources, supply chain, prototyping, and scale-up.

Do not invoke every skill automatically. Route only when its inputs or risks exist. If a companion is unavailable, preserve its required inputs/outputs and provide a bounded review or explicit handoff; do not imply that it ran.

## Maintain a single evidence model

For every material record preserve:

```yaml
id: stable_identifier
status: confirmed | assumed | unresolved | blocked
source: requirement, datasheet revision/page, calculation, vendor rule, test, or standard edition
conditions: min/typ/max and operating context
margin: numeric result or rationale
verification: calculation | simulation | inspection | bench | compliance_test
owner_artifact: schematic | pcb | bom | firmware | mechanical | test
validity: current | stale | superseded
dependencies: [] # stable IDs and revisions/hashes where material
```

Read [references/suite-contract.md](references/suite-contract.md) when creating or merging suite artifacts.

## Orchestration workflow

1. Establish product context and system boundary.
2. Inventory all functional blocks and cross-domain dependencies.
3. Classify risks and choose specialist workstreams.
4. Let specialists own calculations and domain conclusions; preserve their provenance and open questions. Give every network artifact one authoritative physical port/reference-plane map and route its audit ID to all consumers.
5. Reconcile contradictions across voltage, timing, bandwidth, pins, mechanics, thermals, safety, and lifecycle.
6. Feed confirmed domain constraints into `$schematic-pcb-design-intent` before implementation or layout review.
7. Use existing KiCad skills for actual schematic/PCB/library/export work when the user requests those mutations.
8. Merge all verification obligations into `embedded-design/verification-matrix.yaml`. Include cross-domain paths such as return discontinuity -> differential/common conversion -> cable common-mode current -> emissions risk when present.
9. Audit change impact: material/construction, package/model, placement/route, termination, firmware activity, and CAM changes can invalidate downstream evidence. Preserve historical results, mark applicability stale, and assign revalidation before the next gate.
10. Report decisions, assumptions, blockers, residual risks, and the next stage gate.

For each consequential design rule record the mechanism, assumptions and applicable range, benefit, side effects, alternatives, source, owner, and validation. Neither a book heuristic nor a calculator output becomes a universal acceptance rule.

## Completion gate

An end-to-end design plan is not complete merely because every domain has prose. Require:

- no unowned critical interface, rail, external port, load, sensor, clock, safety function, or test point;
- no unresolved contradiction between specialist artifacts;
- implementation constraints assigned to schematic, PCB, BOM, firmware, mechanical, or test;
- every high-risk assumption paired with a source or verification action;
- current authoritative review for time-sensitive component, manufacturer, and regulatory claims;
- a stage-appropriate verification plan covering nominal, limit, startup/shutdown, fault, and environmental behavior.
- reproducible model/tool/input identity for quantitative results, and no stale pre-layout evidence promoted to a post-route or manufacturing pass.

This skill may identify compliance work but must not claim product safety or certification.
