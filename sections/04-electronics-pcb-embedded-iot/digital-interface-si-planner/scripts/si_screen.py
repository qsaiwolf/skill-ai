#!/usr/bin/env python3
"""Screen a digital interconnect using edge time and propagation delay."""

from __future__ import annotations

import argparse
import json
import math


def positive(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def finite(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise argparse.ArgumentTypeError("value must be finite")
    return number


def wave_screen(line_ohm: float, load_ohm: float, driver_source_ohm: float,
                driver_step_v: float) -> dict:
    gamma_load = (load_ohm - line_ohm) / (load_ohm + line_ohm)
    gamma_source = (driver_source_ohm - line_ohm) / (driver_source_ohm + line_ohm)
    launched = driver_step_v * line_ohm / (driver_source_ohm + line_ohm)
    return {
        "classification": "single_boundary_voltage_wave_screen_only",
        "line_characteristic_impedance_ohm": line_ohm,
        "load_impedance_ohm": load_ohm,
        "driver_source_impedance_ohm": driver_source_ohm,
        "driver_thevenin_step_v": driver_step_v,
        "load_voltage_reflection_coefficient": gamma_load,
        "source_voltage_reflection_coefficient": gamma_source,
        "launched_incident_voltage_v": launched,
        "first_reflected_voltage_v": launched * gamma_load,
        "initial_load_voltage_after_arrival_v": launched * (1.0 + gamma_load),
        "warning": "Real, frequency-independent, lossless point-to-point voltage-wave screen before later reflections. Not power delivery, a junction/multidrop solution, or S-parameter conversion.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rise-ns", required=True, type=positive, help="Fastest 10-90%% rise or fall time in ns")
    parser.add_argument("--length-cm", required=True, type=positive, help="Total one-way electrical length in cm")
    parser.add_argument("--prop-ps-per-cm", type=positive, default=65.0, help="One-way propagation delay in ps/cm")
    parser.add_argument("--line-ohm", type=positive, help="Real line characteristic impedance for optional wave screen")
    parser.add_argument("--load-ohm", type=positive, help="Real load impedance for optional wave screen")
    parser.add_argument("--driver-source-ohm", type=positive, help="Real Thevenin source impedance for optional wave screen")
    parser.add_argument("--driver-step-v", type=finite, help="Thevenin source step voltage for optional wave screen")
    args = parser.parse_args()

    wave_values = (args.line_ohm, args.load_ohm, args.driver_source_ohm, args.driver_step_v)
    if any(value is not None for value in wave_values) and not all(value is not None for value in wave_values):
        parser.error("--line-ohm, --load-ohm, --driver-source-ohm and --driver-step-v must be supplied together")

    delay_ns = args.length_cm * args.prop_ps_per_cm / 1000.0
    edge_length_cm = args.rise_ns * 1000.0 / args.prop_ps_per_cm
    length_fraction = args.length_cm / edge_length_cm
    delay_ratio = 2.0 * delay_ns / args.rise_ns
    if length_fraction >= 0.20 or delay_ratio >= 1.0:
        result = "distributed_analysis_recommended"
    elif length_fraction >= 0.10 or delay_ratio >= 0.5:
        result = "borderline_review_models_and_topology"
    else:
        result = "lumped_screening_pass"

    output = {
        "inputs": {"fastest_edge_ns": args.rise_ns, "length_cm": args.length_cm,
                   "propagation_ps_per_cm": args.prop_ps_per_cm},
        "one_way_delay_ns": delay_ns,
        "spatial_edge_length_cm": edge_length_cm,
        "connection_fraction_of_edge": length_fraction,
        "two_delay_over_edge": delay_ratio,
        "screening_result": result,
        "classification": "screening_only",
        "warning": "Use current device, stack-up, topology, connector, and channel models for acceptance.",
    }
    if all(value is not None for value in wave_values):
        output["wave_screen"] = wave_screen(*wave_values)
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
