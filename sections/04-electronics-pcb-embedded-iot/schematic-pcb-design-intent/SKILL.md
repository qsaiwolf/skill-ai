---
name: schematic-pcb-design-intent
description: Convert embedded-system decisions into implementation-ready schematic, footprint, placement, routing, stack-up, DRC, DFM, assembly, and test constraints. Use for pre-layout readiness, cross-domain schematic/PCB intent, or manufacturing-handoff planning; use the existing KiCad skills for actual KiCad authoring, library generation, layout review, and exports.
---

# Schematic and PCB Design Intent

Own the contract between system engineering and EDA implementation. Do not duplicate `$kicad-schematic`, `$kicad-pcb`, `$kicad-bom`, `$kicad-symbol`, `$kicad-footprint`, `$kicad-export`, `$kicad-gerbers`, or `$kicad-panelize`.

## Gather upstream evidence

Inspect requirements and any `embedded-design/` artifacts for architecture, interfaces, power, battery, mixed-signal, loads, control, EMC/ESD, firmware, mechanics, compliance, and verification. Inspect current schematics, PCB, BOM, libraries, fabricator/assembler rules, drawings, and enclosure constraints when present.

Read [references/design-intent-guide.md](references/design-intent-guide.md) for the complete readiness and release checklist. Use `scripts/interconnect_screen.py` for first-pass trace resistance/drop, via aspect ratio, and inductive transient calculations; vendor and validated field-solver constraints remain authoritative.

For drill/pad/escape questions read [references/padstack-tolerance-budget.md](references/padstack-tolerance-budget.md); the helper also screens explicitly defined annular-ring, antipad, and plane-web geometry. For fabrication handoff read [references/fabrication-acceptance.md](references/fabrication-acceptance.md), an original acceptance framework rather than a copied supplier specification.

## Review schematic communication

Check functional hierarchy and signal flow, grouped circuits and IC pins, all power/ground and unused pins, reset/default states, component ratings and manufacturer fields, explicit DNP options, prose/equations describing intent, and callouts for polarity, high voltage, isolation, heat, high current, controlled impedance, differential/Kelvin routing, sensitive nodes, terminations, ESD, and safety.

Do not modify a design merely for visual uniformity. Electrical clarity and unambiguous implementation intent are the goals.

## Verify physical evidence

- Every footprint must be checked against an authoritative current package drawing.
- The exact BOM must have lifecycle, production availability, ratings, package, and real alternative evidence.
- Mechanics must define outline, dimensions, mounting, holes/slots/cutouts, keep-outs, height, connectors/cables, fiducials, coating exclusions, test access, and datums.
- Stack-up and DRC must come from the selected fabricator and assembler, including controlled impedance and special via processes.
- Consume `pcb-stackup.yaml` and channel constraints when present, preserving their IDs and revisions. A nominal material family or impedance number is not an approved construction.
- Separate finished-hole, tool-drill, plating, registration and radial/diametral tolerances. Check functional land, antipad, residual plane web, escape, mask, fill/cap and backdrill constraints against the actual process.

## Convert intent into constraints

Create placement classes and critical-net records for power bypass, switcher hot loops, clocks/crystals, terminations, ESD entries, ADC filters/references, analog/high-impedance paths, differential/controlled-impedance links, Kelvin sensing, high current, high voltage/isolation, thermal parts, mechanical connectors, and test/programming.

For each record state component/net IDs, reason, required geometry/location/layer/reference, forbidden conditions, source, priority, owner, and verification.

At every critical reference transition, name the authorized AC-return component or via structure, nets, placement, and rating. Do not stitch distinct rails unless their circuit and safety owners approve that connection. Do not connect no-connect/reserved pins through a blanket ground rule. Specify guard traces only as engineered return-connected structures with a validated useful band; otherwise omit them. Preserve network-model/audit IDs and exact port/pair maps in connector, via, and cable constraints.

## Outputs and handoff

Create or update `embedded-design/pcb-design-intent.yaml`, plus a schematic-readiness report and manufacturing release manifest. Hand concrete work to the relevant KiCad skill only when the user requests implementation or review in those files.

Define independent design-derived connectivity checks, coupon/test methods and locations, first-article evidence, traceability, deviation/repair approval, and storage/handling/X-out policy. Preserve proposed CAM changes for engineering review; do not silently accept geometry/connectivity/material substitutions or change EDA/CAM files during a report-only review.

## Guardrails

- Do not approve an unverified footprint or substitution.
- Do not use remembered high-voltage spacing; obtain current standards and manufacturer tolerances.
- Do not split or slot a ground plane to separate analog and digital without complete return-current analysis.
- Do not use generic trace-current or via rules as acceptance criteria; use current IPC/vendor/thermal evidence.
- Visually and structurally inspect generated manufacturing outputs rather than trusting successful export.
