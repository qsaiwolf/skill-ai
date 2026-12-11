# Enclosure boundaries and common-mode evidence

## Inventory the boundary

For every cable, connector, shield, power entry, vent, seam, display/window, button, mounting feature and service opening, record the conductive boundary crossed, source/victim paths, intended return or bond, filter/clamp position, isolation/protective-earth requirements, and observable failure mode. Include open/service, assembled and aged states when relevant.

A metal enclosure is not a complete shield plan. Record contact geometry and impedance, coating/paint/anodization exclusions, gasket compression/continuity, seams and fasteners, corrosion/wear, assembly tolerance and repeatability. Identify who owns each mechanical/electrical interface and how it will be verified.

## Follow common-mode current

Trace how PDN noise, package/return inductance, I/O imbalance or reference discontinuity can drive external cable current. Draw the closure path through chassis, cable shield, connected equipment and parasitic capacitance. A local differential signal can still launch common mode through imbalance or return-path conversion.

When channel or S-parameter evidence exists, link its immutable audit/run ID, pair map, frequency band, and differential-to-common conversion terms. Translate that result into a bounded cable-current or emissions hypothesis; do not claim compliance from conversion magnitude alone. Prefer measured common-mode current under a controlled cable/workload setup when practical.

Place filtering/protection at the relevant boundary with a controlled connection for diverted current. Check whether an internal trace or cable bypasses the intended boundary/filter. Choose bonding topology from frequency, geometry, safety, isolation and system connections; do not apply “one end only,” “both ends always,” or “single-point ground” as universal rules.

Pair spacing affects coupling, impedance, trace width/loss and local symmetry. Use the actual geometry and receiver budget rather than “tight pairs” as a universal mitigation. A solid reference and well-controlled transitions may matter more than simply reducing spacing. Consider source edge/drive reduction only while maintaining functional timing and slew requirements.

For ferrites/filters, request operating-bias impedance and evaluate source/load interaction, differential/common insertion behavior, conversion, saturation, light-load peaking, parasitic resonance, damping, and side effects. The power-domain review can own the detailed PDN/filter analysis; keep the EMC hypothesis and test here. A common-mode choke is not a universal cable requirement.

## Controlled before/after tests

Record the hypothesis, one changed mechanism, predicted observable, actual board/firmware/enclosure revision, workload, cable arrangement, grounding, test method, probe/antenna geometry, bandwidth/detector settings as applicable, repeatability, uncertainty and acceptance source. Preserve raw traces and original configuration. Test unchanged controls where practical; a different workload or cable placement can obscure whether the mitigation helped.

Do not equate a lower near-field peak with regulatory compliance. Correlate the appropriate symptom: cable current/emissions, receiver error, rail disturbance, upset/reset, or immunity recovery. State what the measurement can and cannot conclude.

## Safety and artifact

Never remove protective earth, bypass an interlock, defeat insulation/isolation, or expose hazardous nodes for a cleaner measurement. If a proposed RF bond conflicts with the safety boundary, stop that change and request qualified resolution while continuing safe analysis.

Add `boundary_inventory`, `bond_details`, `common_mode_paths`, `network_audit_ids`, and `mitigation_experiments` to `emc-esd.yaml` as relevant. Each record has stable IDs, mechanism, evidence/conditions, mechanical/electrical owner, implementation constraints, residual risks, and verification. Link rail, channel, and firmware workload records rather than duplicating their results.

## Basis

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), grounding/shielding/enclosure discussions. [ADI's high-speed design shielding discussion](https://www.analog.com/media/en/training-seminars/design-handbooks/high-speed-design-tech-sect7b.pdf) provides mechanism-oriented background; [TI high-speed layout guidance](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf) supports reference-path/local-skew checks. Current product-specific standards and safety constraints remain separate evidence.
