# Compliance and risk discovery guide

Paraphrased from Twomey, printed pp. 489-529, plus mains, battery, EMC/ESD, software, and product-planning material.

## Discovery categories

- Product/electrical safety and hazardous energy.
- EMC emissions, immunity, ESD, surge, EFT, RF, magnetic, and conducted behavior.
- Radio spectrum, modular approvals, antenna, coexistence, and scheme-owner certification.
- Batteries, chargers, transport, storage, shipping, labeling, disposal, and recycling.
- Energy efficiency and standby power.
- Materials/substances, declarations, restricted chemicals, waste, packaging, and environmental marks.
- Cybersecurity, software update, vulnerability handling, privacy, data residency, and connected-product rules.
- Accessibility, human factors/usability, instructions, warnings, labels, language, and records.
- Sector schemes: medical, automotive, avionics, space, military, railway, marine, industrial machinery/control, hazardous location, consumer.
- Customer/OEM/carrier/retailer/insurance/quality-system requirements beyond law.

## Source record

```yaml
- id: source_id
  issuer: ""
  title: ""
  identifier: ""
  edition_or_date: ""
  url: ""
  accessed: YYYY-MM-DD
  authority_level: official | standards_body | scheme_owner | accredited_lab | secondary
  applicability: confirmed | likely | research_lead | not_applicable
  rationale: ""
  decision_owner: ""
```

## Compliance matrix record

```yaml
- id: compliance_item_id
  source_ids: []
  market_and_classification: ""
  requirement_summary: ""
  status: research | applicable | not_applicable | verified
  design_implications: []
  evidence_required: []
  test_configuration: []
  operating_modes: []
  samples_and_variants: []
  owner: ""
  schedule_and_cost: ""
  change_or_retest_triggers: []
```

## Risk record

```yaml
- id: risk_id
  hazard_or_failure_effect: ""
  cause_and_sequence: []
  exposed_party_or_system: ""
  severity: ""
  probability_exposure_controllability: ""
  initial_risk: ""
  mitigations:
    inherent_design: []
    protective_measures: []
    information_or_procedure: []
  verification: []
  residual_risk: ""
  owner: ""
  traceability: []
```

## Domain prompts

- Medical: intended use, patient contact, essential performance through EMC, leakage/isolation, alarms, power loss, usability, software lifecycle, cybersecurity, risk management.
- Automotive: supply transients/load dump/reverse/crank, EMC, environment, diagnostics, networks, functional safety, component qualification, OEM rules.
- Avionics/military: environment, deterministic behavior, redundancy, configuration control, verification evidence, long life, controlled sourcing, contract standards.
- Space: radiation effects, thermal vacuum, launch shock/vibration, outgassing, high voltage in vacuum, mission life, approved parts/processes, limited repair.
- Industrial: machinery/electrical safety, functional safety where applicable, isolation, field wiring, EMC, ingress/environment, maintainability, legacy interfaces.

Always research the current governing framework.
