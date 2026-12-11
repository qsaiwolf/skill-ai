---
name: compliance-risk-discovery
description: Discover likely embedded-product regulatory, certification, safety, EMC/radio, battery, environmental, materials, cybersecurity, and sector-specific obligations, and build a preliminary risk/evidence plan. Use early in product development or for compliance-readiness reviews; not for legal advice, formal classification, certification, or approval claims.
---

# Compliance and Risk Discovery

Identify work early enough to change architecture and PCB design. This skill creates a research and evidence plan, not a compliance determination.

## Establish product context

Collect intended use and users, foreseeable misuse, essential performance, hazards, power/radio/battery, external connections, environment, markets/jurisdictions, product sector, service life, manufacturing model, and customer/OEM/quality-system requirements.

Read [references/compliance-risk-guide.md](references/compliance-risk-guide.md) for research categories, risk structure, and artifact fields.

## Research current authoritative sources

Regulations, standards, editions, harmonized lists, interpretations, and product classifications change. Browse or use current official regulator, standards-body, scheme-owner, certification-body, and test-lab sources. Prefer primary sources. Record URL, title, issuer, edition/date, access date, applicability rationale, and uncertainties.

Do not repeat a standard number from the book as if it is current or applicable. Distinguish confirmed requirement, likely requirement, research lead, customer requirement, and inference.

## Build the compliance matrix

Consider product safety, EMC emissions/immunity, radio/spectrum, energy, battery/transport, environmental/substances/recycling, cybersecurity/privacy, accessibility, labeling/documentation, and sector obligations. For medical, automotive, avionics, space, military, industrial, and mains-powered products, use the intended use and actual governing scheme rather than generic domain labels.

Link each candidate requirement to design implications, evidence, test configuration and operating mode, samples, lab/authority decision, schedule, cost, and retest/change triggers.

## Build the risk register

Describe hazard, cause/sequence, hazardous situation or failure effect, exposed party/system, severity, probability/exposure/controllability model appropriate to the domain, initial risk, inherent/design/protective/information mitigations, verification, residual risk, owner, and traceability.

## Outputs

Create or update `embedded-design/compliance-risk.yaml`, containing product classification questions, source register, preliminary compliance matrix, risk register, evidence/traceability plan, test-lab questions, long-lead items, and unresolved applicability decisions.

## Guardrails

- State clearly that the output is preliminary engineering discovery, not legal advice or certification.
- Do not invent paywalled standard text or remembered numeric limits.
- Do not claim compliance from a checklist, successful design review, or passing one subsystem test.
- Require qualified human, authority, customer, or lab confirmation for material classification and approval decisions.
- Treat medical, mains, battery, automotive functional safety, avionics, military, and space conclusions as high consequence.
