# Package-aware controller feasibility

Use this branch when package/escape, concurrent activity, fast edges, high current or quiet analog/reference functions materially affect controller choice. A package with enough balls or a familiar vendor name is not necessarily electrically suitable.

## Exact evidence matrix

| Topic | Evidence to obtain | Decision affected |
| --- | --- | --- |
| Variant and mapping | Production order code, silicon/package revision, pin/ball functions, mux and bank restrictions | Actual pin/peripheral feasibility |
| Power and returns | Rail/bank allocation, power/ground distribution and return adjacency, package parasitics and recommendations | Rail integrity, return transitions, simultaneous switching |
| Electrical models | Exact buffer/package/interconnect model identities, corners, scope and omitted behavior | SI/channel/PDN confidence and vendor questions |
| Concurrency | Supported drive/slew and bank use, simultaneous switching limits and conditions, representative activity | Workload partition, pin plan, validation |
| Escape | Land pattern, pitch, via/trace geometry, reference continuity and fabricator-resolvable stack-up | Layer count, process/yield, routing feasibility |
| Thermal/assembly | Dissipation and real thermal path, solder/reflow/moisture requirements, inspection and rework | Mechanical, assembly, service and qualification |

Verify current manufacturer documents for the exact variant. Do not infer internal ground structure, package planes, simultaneous-switching immunity or power-aware model behavior from a footprint or marketing block diagram. Missing data is a risk/vendor question, not proof that a part is defective.

## Questions for missing evidence

Ask which package and bank combinations were characterized, which power/return and on-die effects the supplied models include, how corners and simultaneous activity were bounded, and which reference/decoupling/escape assumptions matter. Request the actual data or test conditions needed for the decision; do not demand irrelevant proprietary detail as a blanket blocker.

Avoid counting the package twice between a buffer model and separate interconnect model. Check bank rail sharing, reference pins, drive/slew modes and pin choices against actual operating combinations. Constrain a quiet victim by measured/required susceptibility rather than assuming separation alone guarantees isolation.

## Validation matrix

Create representative and bounded combinations: core/memory activity, parallel output banks, serial traffic, sleep/wake and load release, supply/temperature corners, and sensitive clock/reset/analog victims. Record firmware/configuration, activity masks and phase/pattern, measurement markers, rail/transient/error observations, stop limits, recovery, and acceptance source.

Use safe loads and preserve hardware protection. Do not bypass watchdogs or actuator safe states to maximize switching. An isolated peripheral passing does not prove combined activity margin. Planned tests remain planned; model scope may prevent a meaningful simulated simultaneous-switching claim.

## Artifact addition

Add `package_feasibility` within the relevant controller record in `system-architecture.yaml`: exact identity/revision, pin/bank/rail mapping, model manifest/readiness, return/escape findings, thermal/assembly constraints, concurrent-activity matrix, alternatives with rationale, vendor questions and verification. Link interface, rail, stack-up and firmware workload IDs; package or silicon changes trigger an impact review.

Original synthesis of Ritchey, *Right the First Time*, Volume 2 (2007), including John Zasio's BGA/package discussion. Historical vendor comparisons are not reproduced as rankings. [Official IBIS resources](https://ibis.org/ver8.0/) define model formats, not a guarantee that a particular vendor model includes the required package or power effects.
