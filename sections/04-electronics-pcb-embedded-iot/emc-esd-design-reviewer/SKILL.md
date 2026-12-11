---
name: emc-esd-design-reviewer
description: Review embedded electronics for internal noise, emissions, immunity, cable common mode, shielding, grounding and return paths, switcher or motor interference, and ESD port protection. Use for EMC/EMI/ESD design, pre-compliance, unexplained resets or noisy measurements; not for formal certification claims.
---

# EMC and ESD Design Reviewer

Find the physical interference mechanism and turn it into ranked schematic, placement, routing, cable, enclosure, firmware, and test actions. Avoid generic part-placement advice without a current path.

## Build the source-medium-victim model

Inspect operating modes, clocks and edge rates, switching converters, motors/relays, radios, high-current paths, analog/reference/high-impedance nodes, reset/clock/control inputs, external ports/cables, power/ground structure, stack-up, layout, and enclosure.

For every concern identify:

1. source and spectrum or transient;
2. coupling medium: shared impedance, electric field, magnetic field, radiation, cable, connector, aperture, or direct conduction;
3. victim and failure threshold or observed symptom.

Read [references/emc-esd-guide.md](references/emc-esd-guide.md) for the review matrix and ESD sequence.

For cables, shields, enclosures, or boundary filters, read [references/boundaries-and-common-mode.md](references/boundaries-and-common-mode.md). Inventory every penetration and bond, including seams, apertures, coating/contact/gasket behavior and service states; trace common-mode current and its closure rather than assuming a metal enclosure is an effective shield. Consume channel/network mode-conversion evidence by stable ID when it exists.

## Trace return and surge paths

- Map outbound and return current for clocks, fast nets, switcher hot loops, drivers, cable currents, and protection devices.
- Flag plane slots, reference changes without return vias, large loops, long high-impedance nodes, and noisy/sensitive adjacency.
- For each accessible conductive point, trace ESD from strike to clamp to chassis/ground and back. Check what residual voltage reaches the IC and where clamp current flows.

## Rank mitigations by mechanism

Consider slowing edges, reducing source loop area, changing topology, moving blocks, preserving reference planes, differential/twisted signaling, lowering victim impedance, bandwidth limiting, hysteresis/time qualification, filtering, common-mode control, isolation, shield bonding, aperture/seam treatment, and entry-point clamping. Explain which source/path/victim term each action changes.

Reserve DNP footprints for snubbers, ferrites, filters, shields, or clamps only when the design records what will be measured and how population will be decided.

Qualify differential spacing and coupling advice against the actual geometry, impedance, loss, skew, reference path, and measured or bounded common-mode cable current. Evaluate PDN and I/O common-mode sources, ferrite bias/resonance, and matched before/after measurements under the same workload and setup. A common-mode choke is one candidate: verify differential/common insertion behavior, conversion, bias/saturation, parasitics, resonance, and immunity rather than prescribing it for every cable.

## Outputs

Create or update `embedded-design/emc-esd.yaml` with source-medium-victim records, aggressor/victim floor-plan classes, return-path findings, external-port protection, cable/shield strategy, prioritized mitigations, tuning options, operating-mode test matrix, and pre-compliance/debug plan. Feed physical constraints to `$schematic-pcb-design-intent`.

## Guardrails

- A TVS can replace overvoltage with a damaging multiampere current path; verify standoff, clamp/residual voltage, dynamic resistance, capacitance, pulse, return, and system recovery.
- Do not split ground reflexively. Preserve controlled return paths and justify any partition or chassis bond.
- Never remove protective earth, bridge required isolation, or bypass safety interlocks to improve an EMC measurement. Route unresolved safety conflicts to qualified review.
- Do not assert regulatory pass/fail from layout inspection.
- Obtain current limits, test configurations, and product applicability from authoritative standards and the chosen lab.
