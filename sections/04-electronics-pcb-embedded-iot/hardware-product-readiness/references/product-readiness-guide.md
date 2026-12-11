# Hardware product readiness guide

Paraphrased from Twomey, printed pp. 531-540, with manufacturing and lifecycle material from Chapters 11 and 13.

## Evidence ladder

Separate:

1. internal assumption;
2. secondary market observation;
3. direct user interview;
4. observed user behavior or workflow;
5. prototype task/result;
6. paid pilot, order, or other strong commitment.

State sample and selection bias. Do not overgeneralize a small convenience sample.

## Product definition

Record target segment, user and purchaser, environment, problem/job, current alternative, desired outcome, value metric, must-have requirements, unacceptable outcomes, optional features, price/cost assumptions, volume, channel, launch window, and lifecycle.

## Competitive review

Compare product, substitute, workaround, and doing nothing across outcome, usability, performance, reliability, price/total cost, setup, maintenance, ecosystem, distribution, support, compliance, and likely evolution before launch.

## Cost and resource model

Include BOM, PCB/assembly, enclosure/custom parts, test/programming, calibration, yield/scrap/rework, tooling/NRE, certification/lab, software/cloud/license, packaging, freight/duties, channel margin, warranty/service/returns, and development amortization. Record confidence and sensitivity rather than one false-precision number.

## Long-lead and supply chain

For each critical item capture approved vendor/part, capacity, lead time, MOQ, lifecycle, allocation risk, alternate qualification, tooling, quality records, geographic/logistics risk, storage/shelf life, change notification, incoming inspection, and production test.

## Prototype and production gates

- Concept: user/problem and feasibility evidence.
- Engineering prototype: highest technical risks and measurement access.
- Design validation: full requirements, environment, abuse/fault, compliance pretest, mechanics, firmware, and reliability.
- Production validation: real process/tooling/suppliers/test fixtures, yield and cycle time.
- Release: controlled files, approvals, traceability, service/update plan, supply readiness, residual risks accepted.

Adapt names to the project; preserve the evidence.

For PCB incoming/first-article gates record approved site/process and construction revision, lot and coupon/test traceability, linked technical acceptance requirements, representative assembly/reliability results, inspection/sample rationale, failed/deviating items, disposition owner, and requalification triggers. Define approval for site, material, process or CAM changes and for repairs/X-outs; do not assume a purchase description permits them. Read technical acceptance from the project's design-intent record or request it if absent. This is an original application of Ritchey, *Right the First Time*, Volume 2 (2007), fabrication-quality/change-control concepts, not a universal sampling or reliability standard.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
user_and_problem_evidence: []
alternatives_and_competition: []
value_and_pricing: {}
requirements_consensus: []
minimum_and_optional_features: []
resources: []
cost_model: []
long_lead_and_supply_risks: []
prototype_learning: []
manufacturing_readiness: []
stage_gates: []
assumptions: []
open_questions: []
verification_required: []
```
