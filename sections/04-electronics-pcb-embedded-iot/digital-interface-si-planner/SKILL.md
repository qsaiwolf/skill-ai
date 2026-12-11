---
name: digital-interface-si-planner
description: Select or review digital interfaces and signal-integrity implementation for on-board, board-to-board, cable, clock, and wireless links. Use for UART, I2C/SMBus, SPI, LVDS, RS-232/485, CAN, USB, Ethernet, PCIe, SATA, clocks, SerDes, topology, termination, timing, and return-path questions; not for analog sensor chains.
---

# Digital Interface and Signal-Integrity Planner

Create one electrical and physical contract per link. Protocol naming alone is not a design.

## Collect link evidence

For every endpoint capture payload and peak rate, direction/duplex, latency/jitter, distance, topology/node count, cable/connector, voltage/common-mode domain, isolation, hot-plug, clocking, actual rise/fall time or IBIS model, receiver thresholds/timing, error/retry behavior, power, ESD/EMC, and test access.

Read [references/interface-si-guide.md](references/interface-si-guide.md) for interface-specific checks and the artifact schema.

## Screen the physical channel

Use the fastest actual rise or fall time, not bit rate, to estimate whether a connection is electrically distributed. Run `scripts/si_screen.py` when values are available. Show assumed propagation delay per length and its source, one-way flight time, spatial edge length, connection fraction of the edge, `2*Tdelay/Trise`, heuristic result, and reasons it may be insufficient. Its optional wave screen preserves signed source/load voltage reflections and launched voltage for a simple real point-to-point boundary; do not apply it to a junction, multidrop network, power ratio, or S-parameter conversion.

Treat the book-derived 20% spatial-edge and `Trise < 2*Tdelay` criteria as `screening_only`. Escalate by edge behavior, loss, discontinuities, margin and consequences, not a universal bit-rate cutoff. Borderline, high-loss, multidrop, connector-rich, or tight-margin channels need current vendor evidence and usually model-based analysis or measurement. Use `$high-speed-channel-verification` when available; otherwise provide a bounded model/readiness and test-plan handoff without implying simulation occurred.

## Define the implementation contract

For each selected link define topology, routing layers and reference planes, impedance if controlled, source/far-end/branch termination and location, maximum branch/stub, pair geometry/skew and modal normalization where relevant, reference transitions/return vias, voltage translation/isolation, pull-ups/biasing, connector/cable/shield, ESD protection, clock/reset, pin allocation, test method, and acceptance criteria. Distinguish voltage amplitude, power, and signed/log-loss quantities; retain reflection polarity.

Do not require length matching without a timing budget. Convert mismatch into time, including package and material contributions, and compare it with the actual receiver aperture or clock budget. Check local segment and cumulative P/N delay as well as total mismatch; equal final lengths can hide local imbalance. Capture package-model readiness, AC-coupling/bias requirements, and sensitivity to rail noise or simultaneous switching where relevant.

## Outputs

Create or update `embedded-design/interfaces.yaml`. Provide selection tradeoffs, throughput/utilization, topology, SI screening, constraints ready for `$schematic-pcb-design-intent`, and verification plans. Use existing KiCad skills for actual schematic or PCB edits when requested.

Keep protocol/PHY requirements and acceptance-source IDs here; link detailed channel evidence by interface ID rather than duplicating criteria. Record actual construction and model revisions when constraints depend on them. A changed stack-up, package, route, termination, or drive setting requires impact review.

## Guardrails

- Verify current protocol/PHY, transceiver, connector, stack-up, and silicon requirements from primary sources.
- Avoid uncontrolled stubs and reference-plane gaps; follow both outbound and return currents.
- Do not route across a reference gap based on expected differential cancellation. Do not treat a floating or sparsely stitched guard trace as an automatic shield.
- Select the weakest drive/slew that satisfies timing and receiver minimum slew.
- Treat cable links as common-mode, grounding, surge/ESD, and recovery problems as well as data links.
- Include programming/debug access such as JTAG where applicable, but make production exposure a security decision.
