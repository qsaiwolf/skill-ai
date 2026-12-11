#!/usr/bin/env python3
"""Perform transparent first-pass PCB interconnect screening calculations."""

import argparse
import json
import math


def finite(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise argparse.ArgumentTypeError("value must be finite")
    return number


def positive(value: str) -> float:
    number = finite(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be greater than zero")
    return number


def nonnegative(value: str) -> float:
    number = finite(value)
    if number < 0:
        raise argparse.ArgumentTypeError("value must be zero or greater")
    return number


def trace_result(args: argparse.Namespace) -> dict:
    temperature_factor = 1.0 + args.alpha_per_c * (args.temperature_c - 20.0)
    if temperature_factor <= 0:
        raise ValueError("temperature-adjusted resistivity must remain positive")
    resistivity = args.resistivity_20c_ohm_m * temperature_factor
    length_m = args.length_mm * 1e-3
    width_m = args.width_mm * 1e-3
    thickness_m = args.copper_um * 1e-6
    resistance = resistivity * length_m / (width_m * thickness_m)
    voltage_drop = args.current_a * resistance
    loss = args.current_a * voltage_drop
    return {
        "classification": "screening_only",
        "command": "trace",
        "resistivity_at_temperature_ohm_m": resistivity,
        "dc_resistance_ohm": resistance,
        "dc_voltage_drop_v": voltage_drop,
        "dc_power_loss_w": loss,
        "warning": (
            "This is rectangular-conductor DC resistance only. Validate finished copper, "
            "temperature rise, spreading, vias, neck-downs, planes, skin/proximity effects, "
            "and current limits using current fabricator and applicable engineering evidence."
        ),
    }


def via_result(args: argparse.Namespace) -> dict:
    diameter = args.tool_drill_mm if args.tool_drill_mm is not None else args.finished_hole_mm
    ratio = args.board_thickness_mm / diameter
    return {
        "classification": "fabrication_screening_only",
        "command": "via-aspect",
        "aspect_ratio": ratio,
        "diameter_basis": "tool_drill" if args.tool_drill_mm is not None else "finished_hole",
        "diameter_mm": diameter,
        "maximum_screening_ratio": args.max_aspect_ratio,
        "screening_pass": None if args.max_aspect_ratio is None else ratio <= args.max_aspect_ratio,
        "warning": (
            "Use actual drilled/plated span for board-thickness-mm and the same diameter "
            "basis as the selected fabricator's limit. No default acceptance ratio is assumed. "
            "Check plating, annular ring, stack-up, reliability and qualified process separately."
        ),
    }


def padstack_result(args: argparse.Namespace) -> dict:
    if args.min_antipad_mm > args.max_antipad_mm:
        raise ValueError("min-antipad-mm must not exceed max-antipad-mm")
    ring = (args.min_pad_mm - args.max_drill_mm) / 2 - args.hole_to_pad_offset_radial_mm
    clearance = ((args.min_antipad_mm - args.max_obstacle_mm) / 2
                 - args.obstacle_to_antipad_offset_radial_mm)
    web = args.min_pitch_mm - args.max_antipad_mm - args.antipad_pair_closing_mm
    comparisons = {}
    for name, actual, limit in (
        ("annular_ring", ring, args.required_annular_ring_mm),
        ("antipad_clearance", clearance, args.required_antipad_clearance_mm),
        ("plane_web", web, args.required_plane_web_mm),
    ):
        if limit is not None:
            comparisons[name] = {"required_mm": limit, "margin_mm": actual - limit,
                                 "within_supplied_budget": actual >= limit or math.isclose(
                                     actual, limit, rel_tol=1e-12, abs_tol=1e-12)}
    return {
        "classification": "geometry_screening_only", "command": "padstack",
        "minimum_annular_ring_mm": ring, "minimum_antipad_clearance_mm": clearance,
        "minimum_plane_web_mm": web, "budget_comparisons": comparisons,
        "warning": "Circular features and explicit worst-case dimensions/relative offsets only. "
                   "Negative values indicate geometric overlap/breakout. No process yield, "
                   "electrical clearance, impedance, reliability or fabrication approval is implied.",
    }


def transient_result(args: argparse.Namespace) -> dict:
    voltage = args.loop_inductance_nh * args.di_dt_a_per_us * 1e-3
    return {
        "classification": "screening_only",
        "command": "inductive-transient",
        "induced_voltage_v": voltage,
        "warning": (
            "This applies V=L*di/dt to a stated lumped loop inductance. Validate the "
            "current loop, distributed parasitics, device behavior, and measurement bandwidth."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Screen PCB trace, via, padstack, or inductive interconnect constraints."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    trace = subparsers.add_parser("trace", help="estimate rectangular-trace DC loss")
    trace.add_argument("--length-mm", type=positive, required=True)
    trace.add_argument("--width-mm", type=positive, required=True)
    trace.add_argument("--copper-um", type=positive, required=True)
    trace.add_argument("--current-a", type=nonnegative, required=True)
    trace.add_argument("--temperature-c", type=finite, default=20.0)
    trace.add_argument("--resistivity-20c-ohm-m", type=positive, default=1.724e-8)
    trace.add_argument("--alpha-per-c", type=nonnegative, default=0.00393)
    trace.set_defaults(handler=trace_result)

    via = subparsers.add_parser("via-aspect", help="screen drill span/diameter with explicit basis")
    via.add_argument("--board-thickness-mm", type=positive, required=True)
    diameter = via.add_mutually_exclusive_group(required=True)
    diameter.add_argument("--finished-hole-mm", type=positive)
    diameter.add_argument("--tool-drill-mm", type=positive)
    via.add_argument("--max-aspect-ratio", type=positive, help="supplier limit on the same diameter basis")
    via.set_defaults(handler=via_result)

    pad = subparsers.add_parser("padstack", help="circular land/antipad/web worst-case geometry")
    for name in ("min-pad-mm", "max-drill-mm", "min-antipad-mm", "max-antipad-mm",
                 "max-obstacle-mm", "min-pitch-mm"):
        pad.add_argument("--" + name, type=positive, required=True)
    for name in ("hole-to-pad-offset-radial-mm", "obstacle-to-antipad-offset-radial-mm",
                 "antipad-pair-closing-mm"):
        pad.add_argument("--" + name, type=nonnegative, required=True)
    for name in ("required-annular-ring-mm", "required-antipad-clearance-mm", "required-plane-web-mm"):
        pad.add_argument("--" + name, type=nonnegative)
    pad.set_defaults(handler=padstack_result)

    transient = subparsers.add_parser(
        "inductive-transient", help="calculate V=L*di/dt from stated lumped values"
    )
    transient.add_argument("--loop-inductance-nh", type=nonnegative, required=True)
    transient.add_argument("--di-dt-a-per-us", type=nonnegative, required=True)
    transient.set_defaults(handler=transient_result)

    args = parser.parse_args()
    try:
        result = args.handler(args)
        output = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    except (ValueError, OverflowError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
