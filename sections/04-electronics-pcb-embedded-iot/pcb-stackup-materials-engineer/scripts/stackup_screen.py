#!/usr/bin/env python3
"""Thickness interval closure and ideal plane capacitance; no field solver."""

import argparse
import json
import math
from pathlib import Path


def number(value, name, *, zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    if not math.isfinite(value) or (value < 0 if zero else value <= 0):
        raise ValueError(f"{name} must be finite and {'nonnegative' if zero else 'positive'}")
    return float(value)


def obj(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def interval(value, name):
    obj(value, name)
    values = [number(value.get(k), f"{name}.{k}") for k in ("min", "nominal", "max")]
    if values != sorted(values):
        raise ValueError(f"{name} must satisfy min <= nominal <= max")
    return values


def rlgc_result(value):
    value = obj(value, "rlgc_screen")
    frequency = number(value.get("frequency_hz"), "rlgc_screen.frequency_hz")
    resistance = number(value.get("r_ohm_per_m"), "rlgc_screen.r_ohm_per_m", zero=True)
    inductance = number(value.get("l_h_per_m"), "rlgc_screen.l_h_per_m")
    conductance = number(value.get("g_s_per_m"), "rlgc_screen.g_s_per_m", zero=True)
    capacitance = number(value.get("c_f_per_m"), "rlgc_screen.c_f_per_m")
    omega = 2.0 * math.pi * frequency
    r_ratio = resistance / (omega * inductance)
    g_ratio = conductance / (omega * capacitance)
    result = {
        "classification": "rlgc_identity_screen_only",
        "frequency_hz": frequency,
        "r_over_omega_l": r_ratio,
        "g_over_omega_c": g_ratio,
        "lossless_characteristic_impedance_ohm": math.sqrt(inductance / capacitance),
        "lossless_phase_velocity_m_per_s": 1.0 / math.sqrt(inductance * capacitance),
        "warning": "Per-unit-length values and conventions are user supplied. Lossless identities and low-loss ratios are not a field solution or broadband channel model.",
    }
    if "max_low_loss_ratio" in value:
        limit = number(value["max_low_loss_ratio"], "rlgc_screen.max_low_loss_ratio", zero=True)
        result["low_loss_comparison"] = {
            "supplied_ratio_limit": limit,
            "conductor_ratio_within_limit": r_ratio <= limit,
            "dielectric_ratio_within_limit": g_ratio <= limit,
            "both_conditions_within_limit": r_ratio <= limit and g_ratio <= limit,
        }
    return result


def calculate(data):
    obj(data, "input")
    if data.get("units") != "mm":
        raise ValueError("units must be mm; convert all thicknesses explicitly")
    basis = data.get("thickness_basis")
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError("thickness_basis must explain non-overlapping thickness accounting")
    target = interval(data.get("target_thickness"), "target_thickness")
    layers = data.get("layers")
    if not isinstance(layers, list) or not layers:
        raise ValueError("layers must be a nonempty list")
    seen = set()
    values = []
    for layer in layers:
        obj(layer, "layer")
        identity = layer.get("id")
        if not isinstance(identity, str) or not identity.strip() or identity in seen:
            raise ValueError("layer IDs must be nonempty unique strings")
        seen.add(identity)
        values.append(interval(layer.get("thickness"), identity + ".thickness"))
    totals = [math.fsum(v[i] for v in values) for i in range(3)]
    # Absorb only roundoff at mm scale, not meaningful manufacturing tolerances.
    def ge(a, b):
        return a >= b or math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)

    result = {
        "classification": "screening_only",
        "thickness_basis": basis,
        "layer_count": len(layers),
        "total_thickness_mm": dict(zip(("min", "nominal", "max"), totals)),
        "target_thickness_mm": dict(zip(("min", "nominal", "max"), target)),
        "nominal_within_target_interval": ge(totals[1], target[0]) and ge(target[2], totals[1]),
        "full_interval_within_target": ge(totals[0], target[0]) and ge(target[2], totals[2]),
        "lower_margin_mm": totals[0] - target[0],
        "upper_margin_mm": target[2] - totals[2],
        "warning": "Conservative interval sums, not process yield or fabrication approval. "
                   "Check accounting, correlated tolerances, supplier construction and electrical corners.",
    }
    if "plane_capacitance" in data:
        plane = obj(data["plane_capacitance"], "plane_capacitance")
        er = number(plane.get("relative_permittivity"), "relative_permittivity")
        area = number(plane.get("overlap_area_mm2"), "overlap_area_mm2", zero=True)
        spacing = number(plane.get("dielectric_thickness_mm"), "dielectric_thickness_mm")
        result["ideal_plane_capacitance_f"] = 8.8541878128e-12 * er * area * 1e-6 / (spacing * 1e-3)
        result["plane_warning"] = (
            "Ideal uniform parallel plates only; excludes fringe, voids, "
            "vias, loss, inductance and distributed resonances. Not PDN sign-off."
        )
    if "rlgc_screen" in data:
        result["rlgc_screen"] = rlgc_result(data["rlgc_screen"])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON construction; see references/helper-usage.md")
    args = parser.parse_args()
    try:
        result = calculate(json.loads(args.input.read_text(encoding="utf-8")))
        output = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
