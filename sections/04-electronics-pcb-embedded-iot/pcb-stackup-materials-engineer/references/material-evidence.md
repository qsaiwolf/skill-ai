# Material evidence and substitutions

## Separate four kinds of identity

1. Manufacturer and product family.
2. Exact core/prepreg construction: reinforcement/glass style, resin content, cured thickness, copper foil and treatment.
3. Fabricator process: press cycle, resin flow, etch/plating, drill/desmear, finish, and tolerances.
4. Measurement context: method, frequency, axis, temperature, moisture conditioning, and sample construction.

Record an unknown rather than borrowing a value from a different construction. Distinguish specification limits from typical measurements and design values intended for a particular modeling method. Do not average conflicting data without resolving the methods.

## Electrical interpretation

Dk affects geometry-dependent impedance and delay; Df is only one contributor to channel loss. Conductor geometry, copper roughness and treatment, skin/proximity effects, reference planes, vias, connectors, and launch structures also matter. Do not infer insertion loss directly from a Df ranking.

When correlating a loss model to coupons, fit only uncertain parameters with defensible physical meaning. Do not inflate Df to absorb missing roughness, fixture, or geometry error. Record fit data, parameter bounds, and residuals, then reserve independent frequency points, structures, or coupons for validation. Use `$s-parameter-network-auditor` when available to preserve network-file port/reference/band evidence before comparison.

Glass and resin are not spatially homogeneous at every routing scale. Differential legs can sample different local material environments; the risk depends on construction, route direction, trace geometry, length, and the timing budget. Ask about spread glass, route angle, or alternative construction only when useful, and validate the resulting geometry. Do not import a universal route angle or matching length.

For symmetric differential structures, differential impedance relates to the coupled odd-mode impedance; it is not generally twice the impedance of an isolated trace. Solver reference conventions must match the claimed quantity.

## Mechanical and process interpretation

Compare expansion by axis and temperature range, Tg and its method, decomposition/delamination measures, moisture behavior, adhesion, CAF evidence, thermal cycles, and supported assembly/rework. A higher Tg is not sufficient proof of reliability. Specialized materials, including PTFE-containing systems, require a qualified compatible fabrication process; do not reject or approve an entire material class from a historical generalization.

## Minimum substitution matrix

| Topic | Required comparison | Revalidation owner |
| --- | --- | --- |
| Construction and thickness | Exact core/prepreg, pressed tolerance, copper and mask basis | Stack-up/mechanical |
| Dk, Df, weave, foil | Comparable methods/conditions and uncertainty | SI/channel |
| Plane spacing and via geometry | Capacitance, return continuity, escape, drill/plating spans | PDN/PCB |
| Thermal and reliability | Assembly, moisture, expansion, adhesion, qualified process | Manufacturing/reliability |
| Acceptance evidence | Site/process changes, coupons, traceability, first article | Release owner |

“FR-4, same nominal thickness” is insufficient equivalence evidence. Request the missing comparison and affected reanalysis before approval.

## Primary references

- [Isola FR408HR](https://www.isola-group.com/pcb-laminates-prepreg/fr408hr-laminate-and-prepreg/): obtain current construction-specific data; product headline values are not a complete cross-section.
- [TI high-speed layout guidelines, SPRAAR7](https://www.ti.com/lit/an/spraar7j/spraar7j.pdf): reference planes, local differential matching, weave, and via considerations. Device-specific numerical rules remain scoped to their stated interfaces.
- [Rogers RO3000/RO3200 processing guidance](https://www.rogerscorp.com/-/media/project/rogerscorp/documents/advanced-electronics-solutions/english/fabrication-information/quick-reference-processing-guidelines-ro3000-and-ro3200-laminates.pdf): material-specific processing evidence, not a general PTFE prohibition.

Check revisions and applicability when using these sources on a live design.
