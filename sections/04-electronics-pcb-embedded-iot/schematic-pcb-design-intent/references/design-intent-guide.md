# Schematic-to-PCB design-intent guide

Paraphrased from Twomey, printed pp. 407-467, with upstream constraints from the rest of the book.

## Schematic readiness

- functional sheets, hierarchy, left-to-right flow where useful, and stable net names;
- related components grouped and annotated with function, equations, limits, and test intent;
- IC pins grouped by function, power/ground visible, unused pins explicitly treated;
- component value/function, tolerance, ratings, package/footprint, manufacturer part, lifecycle, and notes;
- DNP placeholders justified with default state and evidence for population;
- reset, startup, enable, power sequence, and actuator-safe state clear;
- high voltage/current, isolation, heat, polarity, sensitive nodes, clock, termination, differential/Kelvin, ESD, and layout constraints called out;
- programming, debug, boundary scan, test points, calibration, and production-test access.

## Footprint evidence

Verify source drawing revision, package variant, pin/pad mapping, pin 1 and polarity, pad and drill/plating, exposed pad, mask and paste, courtyard/body/max extents, assembly and silkscreen, height/3D fit, keep-outs, thermal recommendation, and fabricator/assembler capability. Imported library origin is not proof.

## Mechanical and stack-up

Define outline, dimensions and tolerances, mounting/support and flex, holes/slots/cutouts, edge/hole/component/copper keep-outs, height zones, connectors/cable/strain relief, chassis bonds, fiducials, tooling, coating exclusions, bed-of-nails access, panel, and enclosure datums.

Choose stack-up with the fabricator. Keep a close solid ground reference under primary component/signal layers. Put ground between sensitive signal layers where justified. Adjacent signal layers should avoid long broadside parallelism. Plane-pair capacitance does not replace local bypass.

## Placement order

1. Outline, mounting, cutouts, heights, and keep-outs.
2. Mechanically fixed connectors, controls, displays, and sensors.
3. Closely connected devices oriented for short, untangled paths.
4. Entry protection, line terminations, switcher hot loops/feedback, ADC filters/references, clocks/crystals, and bypass.
5. Analog, high-speed, high-current, current-sense, thermal, and other critical parts.
6. Separate aggressors and victims while preserving return references.
7. General parts, then service/probe/inspection/assembly review.

## Routing rules

- Follow outbound and return currents; keep a continuous reference under signals.
- Derive controlled impedance from the real stack-up; include layer/reference transitions and return vias.
- For each reference transition state source/destination references, the authorized AC-return path, component/via IDs, placement, and verification. A capacitor between distinct rails requires circuit/safety-owner approval.
- Length-match only from an actual timing/skew budget.
- Route Kelvin sense independently to the element terminals.
- Size power paths for voltage drop, dissipation, temperature rise, pulse, and fault.
- Minimize high-speed bends/vias; avoid acute fabrication angles.
- Use through vias by default when feasible. Blind/buried/microvia/via-in-pad requires density need, process, aspect ratio, fill/cap, reliability, cost, and vendor agreement.
- Engineer thermal vias and spreading copper as a complete junction-to-ambient path.
- Intercept ESD at the connector with short strike and return paths outside victim routes.
- Guard traces and ground fills require defined return connections, stitch geometry, and useful-band evidence; remove islands and avoid unintended resonant or return-path structures.
- Do not ground reserved or no-connect pins without current manufacturer authorization.

## DRC categories

Short/open/unrouted/pin connection, copper clearance and width, neck-down and pad entry, corners, via type/size/aspect/annular ring, hole-to-hole, plane clearance/thermal relief, mask/paste expansion and solder dam, silkscreen, courtyard and height, edge and keep-out, differential/length/impedance, high voltage/isolation, and assembly constraints.

## Manufacturing release manifest

Copper, solder mask, paste, silkscreen, outline/mechanical, drill/route, netlist/IPC-356 where used, stack-up and impedance table, fabrication drawing/notes, assembly drawing/notes, BOM, pick-and-place, approved substitutions, panel details, programming/calibration/test instructions, and revision/readme. Review renderings and file contents.

## Artifact skeleton

```yaml
schema_version: 1
project: project_id
schematic_intent: []
component_and_library_evidence: []
mechanical_constraints: []
stackup_and_fabrication: {}
stackup_record_ids: []
channel_constraint_ids: []
network_audit_ids: []
port_and_pair_maps: []
padstack_budgets: []
placement_classes: []
critical_nets: []
power_and_return_constraints: []
thermal_constraints: []
test_and_programming: []
manufacturing_release: []
fabrication_acceptance: []
release_manifest: []
cam_deviations: []
first_article_evidence: []
handling_requirements: []
assumptions: []
open_questions: []
verification_required: []
```
