---
name: pcb-stackup-materials-engineer
description: Engineer or review multilayer PCB stack-ups, laminate and prepreg constructions, controlled impedance, loss, glass-weave skew, thickness tolerances, via feasibility, and material substitutions. Use when stack-up or material choices affect electrical or fabrication margins; not for generic PCB layout or automatic fabrication approval.
---

# PCB Stack-up and Materials Engineer

Produce a fabricator-resolvable construction with explicit electrical, mechanical, and process evidence. A material family name and a nominal board thickness are not a stack-up.

## Establish the constraints

Inspect interface edge rates, channel and PDN budgets, routing/escape needs, mechanical thickness and tolerances, environment, assembly cycles, reliability requirements, cost, and the selected fabricator's current capabilities. Record exact source revisions. Missing information becomes an assumption or question, not a fabricated material property.

Read [references/stackup-workflow.md](references/stackup-workflow.md) for construction, tolerance, and release checks. Read [references/material-evidence.md](references/material-evidence.md) when comparing materials, interpreting Dk/Df, or approving a substitution.

## Develop and compare candidates

1. Assign each copper layer its signal/power/reference role. Map critical nets, reference continuity, and every layer transition, including return vias and connector/package transitions.
2. Obtain exact core and prepreg constructions: cured thickness ranges, glass styles, resin content, copper type and finished thickness, surface treatment, and solder mask. Distinguish nominal catalog data from the fabricator's pressed construction.
3. Close the thickness budget without double-counting copper, cores, plating, or coating. Check symmetry, manufacturability, drill spans, escape space, and residual plane webs around antipads.
4. Associate each electrical property with frequency, direction, test method, construction, and conditioning. Do not apply one headline Dk to every layer or substitute Df alone for channel loss. Keep RLGC units, reference structure, time convention, and frequency dependence explicit.
5. Define impedance/loss/skew questions and run a compatible solver only if models, geometry, and a tool are available. Separate conductor, dielectric, copper-roughness, and discontinuity contributions. Evaluate fabrication corners and actual reference/return geometry, not just nominal impedance.
6. Reconcile channel loss/skew, PDN plane geometry, thermal/assembly behavior, via reliability, mechanical constraints, yield, availability, and cost. Record benefits, side effects, alternatives, and verification for each rule.
7. Obtain fabricator review of the proposed construction and controlled tolerances. Material, foil, resin, thickness, plating, or CAM changes invalidate affected analyses until rechecked.

## Calculations and dependencies

The bundled, Python-standard-library helper `scripts/stackup_screen.py` checks thickness closure, optionally estimates ideal plane capacitance, and can screen supplied per-unit-length RLGC identities and both low-loss conditions. Read [references/helper-usage.md](references/helper-usage.md) before using it. These calculations do not predict impedance, channel loss, distributed PDN behavior, or manufacturing yield.

This skill works without other skills or a solver for evidence review and planning. Quantitative impedance/loss sign-off requires the user's actual construction, suitable 2D/3D solver or measured evidence, and current supplier agreement; those are not bundled. If unavailable, return the missing-input list and planned analyses. Do not install tools, contact suppliers, or edit EDA files unless requested.

## Deliverable and gate

For artifact work, create or update `embedded-design/pcb-stackup.yaml` using the reference schema; for a review, report findings in the requested format. Include candidate rationale, material evidence register, layer cross-section with tolerances, reference-transition map, RLGC/loss conventions, solver inputs/results or explicit gaps, substitution matrix, and coupon-fit/independent-validation requirements. Use `$s-parameter-network-auditor` for supplied coupon/network files when available and preserve its audit IDs.

An approved construction requires thickness closure, corner evidence appropriate to the risk, resolved critical return/via issues, and recorded fabricator agreement. A helper result alone is never fabrication-ready. Interface requirements may come from `$digital-interface-si-planner`; `$high-speed-channel-verification` and `$power-tree-pdn-reviewer` can consume the construction, and `$schematic-pcb-design-intent` can own release constraints when those companions are installed.
