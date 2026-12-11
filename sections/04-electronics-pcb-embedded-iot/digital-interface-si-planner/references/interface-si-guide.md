# Interface and SI guide

Paraphrased from Twomey, printed pp. 73-124 and PCB interconnect pp. 455-457.

## Common interface review

Every link needs payload versus line-rate budget, direction/duplex/topology, addressing/arbitration/ownership, framing/clocking/flow control, timeout/error/retry/recovery, electrical levels/common mode, termination/bias/isolation/power, actual edge/load/fanout, return reference, connector/cable, ESD, reset/hot-plug behavior, debug, and test acceptance.

## Selection cues

- UART: clock mismatch, framing, levels, grounding, cable, and error handling.
- I2C/SMBus: calculate pull-up/rise time from capacitance; verify addressing, voltage domains, arbitration, clock stretching, timeout, and stuck-bus recovery.
- SPI: mode, edge timing, chip selects, fanout, simultaneous switching, return path, and slave-output contention.
- LVDS: pair/reference geometry, common-mode range, termination, and channel budget.
- RS-232: correct level transceiver, grounding, cable, connector, and handshake subset.
- RS-485: linear bus, endpoint terminations, failsafe bias, unit loads, common mode, isolation, direction control, surge, and ESD.
- CAN: bitrate/length, topology/stubs, endpoint termination, transceiver, common mode, isolation, protection, and protocol recovery.
- USB: role/generation/connector, Type-C behavior where relevant, power negotiation, ESD, controlled differential channel, enumeration, and compliance.
- Ethernet: PHY/speed, MAC/stack, magnetics, connector, isolation/bonding, cable, power, protection, clocks, and compliance.
- PCIe/SATA/SerDes: generation/lanes, loss/discontinuity budget, impedance, reference clock, vias/connectors/packages, equalization, and compliance.
- Wireless: range, throughput, latency, duty, power, antenna/keep-out, coexistence, security, module versus chip, certification, and regional rules.

## Clock distribution

Budget source jitter, buffer delay/skew, flight time, package/connector delay, load-dependent edges, and receiver setup/hold or aperture. Prefer point-to-point or dedicated outputs over branched trees with long stubs.

## Wave, termination, and modal worksheet

For each relevant boundary record Thevenin source voltage/impedance, line impedance, load/branch impedances, physical topology, and observation time/plane. For a simple real load boundary, retain the signed voltage coefficient `Gamma=(Zload-Z0)/(Zload+Z0)`. Launched voltage is `Vs*Z0/(Rs+Z0)`. These are voltage-wave quantities, not power or arbitrary S-parameter formulas. Analyze all branches at a junction and record both source and far-end termination so an accidental double termination is visible.

For coupled/differential structures declare odd/even excitation and the differential/common voltage/current normalization before translating impedances. Uncoupled equal lines retain the same odd- and even-mode characteristic impedance under the modal definition; do not replace it with differential/common port impedances. Track modal delay and asymmetry through packages, vias, connectors, and reference transitions.

The optional `si_screen.py` wave flags are `--line-ohm`, `--load-ohm`, `--driver-source-ohm`, and `--driver-step-v`; supply all four together. They model the first load arrival on a real, lossless point-to-point line before later reflections. They do not solve multidrop, loss, coupling, or frequency dependence.

## Artifact skeleton

For risk-bearing channels, keep exact generation/mode, electrical acceptance-source IDs, package/model readiness, actual construction, local/total delay and AC-coupling/bias constraints here. Link channel-analysis results rather than copying requirements into a competing record. Edge/discontinuity/loss/margin risks, not a universal rate cutoff, determine escalation. This addition is informed by Ritchey, *Right the First Time*, Volume 2 (2007), complete-channel and local-skew discussions.

```yaml
schema_version: 1
project: project_id
interfaces:
  - id: interface_id
    status: assumed
    endpoints: []
    protocol: ""
    payload_peak_bps: 0
    line_rate_bps: 0
    topology: point_to_point | multidrop | bus | star | wireless
    length: {value: 0, unit: mm}
    fastest_edge: {value: 0, unit: ns, source: ""}
    voltage_domain: ""
    clocking: ""
    error_recovery: ""
    physical_constraints: {}
    termination_and_wave_conventions: {}
    modal_definitions: {}
    requirement_ids: []
    acceptance_sources: []
    package_and_model_readiness: []
    delay_and_skew_segments: []
    ac_coupling_and_bias: []
    supply_sensitivity: []
    channel_verification_ids: []
    construction_revision: ""
    protection: {}
    verification: []
assumptions: []
open_questions: []
verification_required: []
```
