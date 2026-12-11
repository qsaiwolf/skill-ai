---
name: hardware-product-readiness
description: Evaluate an embedded hardware product for user need, value, competing alternatives, viable pricing and cost, resources, specification consensus, prototype feedback, supply chain, custom tooling, manufacturability, and scale-up readiness. Use for product or production planning, not for detailed electrical design review.
---

# Hardware Product Readiness

Connect engineering choices to a real user problem, viable product, supply chain, and production process. Do not alter the user's product strategy merely because another market appears attractive.

## Frame the product

Collect target user and context, problem/job, current workaround, desired outcome, evidence of demand, unacceptable outcomes, intended markets, expected volume, target price and margin, launch window, lifecycle/service, and product variants.

Read [references/product-readiness-guide.md](references/product-readiness-guide.md) for evidence and gate criteria.

## Validate need and value

- Separate user observations and interview evidence from team assumptions.
- Compare direct competitors, substitutes, do-nothing behavior, and likely future alternatives.
- State the value proposition as user outcome, differentiator, and evidence.
- Check whether selling price, channel costs, warranty/service, certification, manufacturing, logistics, and development amortization can support the business case.

## Establish execution readiness

Inventory engineering skills, budget, schedule, test equipment, software/tooling, labs, suppliers, contract manufacturers, partners, and approval authorities. Obtain decision-owner consensus on measurable requirements and separate the minimum useful product from optional features.

Identify long-lead ICs, displays, radios, batteries, connectors, custom mechanics, molds, certifications, firmware, test fixtures, and production equipment early. Track supply capacity, lifecycle, alternates, tooling ownership, lead time, quality evidence, and change notification.

## Use prototypes as evidence

Define each prototype's question and acceptance criteria. Gather target-user feedback as observed behavior and structured findings, not only preference quotes. Run engineering prototypes, EVT/DVT/PVT or the project's equivalent, and pilot production with explicit entrance/exit criteria.

For PCB production, add incoming and first-article gates tied to the qualified supplier site/process, approved material/construction revisions, representative reliability evidence, lot traceability, and change notification. A supplier capability claim or one working board does not qualify an alternate process. Technical coupon/geometry/connectivity acceptance belongs in the design-intent record; track its owner, evidence, deviations and release decision here.

## Outputs

Create or update `embedded-design/product-readiness.yaml` with user/problem evidence, alternatives, value and pricing assumptions, resource plan, requirements consensus, minimum feature set, risk/long-lead register, prototype learning plan, supply-chain and DFM readiness, production gates, and open decisions.

## Guardrails

- Do not present market assumptions as validated facts.
- Do not treat a functional prototype as manufacturing or compliance readiness.
- Do not select suppliers or commit spend unless the user requests and authorizes that action.
- Preserve engineering safety, reliability, and compliance requirements when evaluating cost reduction.
