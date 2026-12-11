---
name: battery-pack-and-runtime-planner
description: Design or review battery-powered embedded systems from duty-cycle runtime through cell chemistry, series/parallel pack topology, protection/BMS, charging, power path, mechanics, thermal behavior, transport, and validation. Use for batteries, packs, chargers, fuel gauges, runtime, or battery safety; use the power skill for downstream rails and PDN.
---

# Battery Pack and Runtime Planner

Treat the cell, pack, protection, charger, power path, mechanics, environment, and host policy as one system. Nameplate capacity is not a runtime guarantee.

## Model the use case

Collect voltage window, load states and durations, peak pulses, desired runtime, temperature, storage/shelf life, cycle/calendar life, recharge or replacement behavior, charger input, size/mass, service model, environment, markets, and candidate cells.

Read [references/battery-guide.md](references/battery-guide.md) for cell, pack, charger, and artifact details. Use `scripts/runtime_budget.py` for a repeatable state-based first-pass estimate.

## Size with conditional data

- Calculate time-weighted average current and energy, then separately check pulse droop and recovery.
- Fit the system UVLO/regulator input window to discharge curves at relevant load, temperature, age, and cutoff.
- Include converter efficiency and quiescent current over the operating voltage, not as one optimistic constant when it materially varies.
- Apply an explicit capacity factor for rate, cold, aging, storage, and vendor-test mismatch; cite its source.

## Define the pack and charger

Compare chemistry using voltage, energy/power density, internal resistance, self-discharge, temperature, life, safety, charge method, cost, sourcing, and transport. Define series/parallel cell matching, branch and pack protection, balancing, current/voltage/temperature sensing, fuse, thermistor, connector, wire/current sharing, enclosure, venting/swelling, traceability, and production tests.

Charging must follow the exact cell/pack requirements. Capture voltage/current/temperature limits, phases, timers, termination, recharge, preconditioning, power-path/load sharing, input limits, reverse behavior, faults, and user indication.

## Outputs

Create or update `embedded-design/battery-system.yaml`. Provide runtime scenarios, cell comparison, pack topology, protection/BMS and balancing requirements, charger/power-path contract, mechanical/thermal hazards, vendor questions, firmware policy, transport/storage needs, and qualification tests.

## Safety boundary

- Require current cell, pack, BMS, charger, and vendor documents.
- Treat capacity and chemistry generalizations as screening only.
- Treat battery transport, product safety, disposal, and regional rules as live authoritative research.
- High-energy or custom rechargeable packs require qualified pack-vendor and safety review.
- Do not claim pack safety, shipping eligibility, or compliance from this skill alone.
