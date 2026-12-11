#!/usr/bin/env python3
"""Bounded lumped PDN screening and complex two-port shunt-through conversion."""

import argparse
import csv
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


def text_field(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a nonempty string")
    return value


def band(data):
    low = number(data.get("valid_min_hz"), "valid_min_hz")
    high = number(data.get("valid_max_hz"), "valid_max_hz")
    if low > high:
        raise ValueError("valid_min_hz must not exceed valid_max_hz")
    return low, high


def checked_frequencies(values, low, high):
    if not isinstance(values, list) or not values:
        raise ValueError("frequencies_hz must be a nonempty list")
    frequencies = [number(v, "frequency_hz") for v in values]
    if any(b <= a for a, b in zip(frequencies, frequencies[1:])):
        raise ValueError("frequencies must be strictly increasing with no duplicates")
    if frequencies[0] < low or frequencies[-1] > high:
        raise ValueError("frequency outside the declared valid band; no extrapolation")
    return frequencies


def impedance_record(frequency, impedance):
    if not (math.isfinite(impedance.real) and math.isfinite(impedance.imag)):
        raise ValueError("non-finite impedance; check units, scales and singularities")
    return {"frequency_hz": frequency, "z_real_ohm": impedance.real,
            "z_imag_ohm": impedance.imag, "z_magnitude_ohm": abs(impedance)}


def positive_integer(value, name):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return value


def model_impedance(frequency, branches, common_r, common_l):
    omega = 2 * math.pi * frequency
    admittances = [count / complex(r, omega * l - (0 if c is None else 1 / (omega * c)))
                   for count, r, l, c in branches]
    admittance = complex(math.fsum(y.real for y in admittances),
                         math.fsum(y.imag for y in admittances))
    return complex(common_r, omega * common_l) + 1 / admittance


def refine_log_peak(left_hz, right_hz, magnitude, iterations):
    """Golden-section maximum search inside a positive-frequency bracket."""
    left, right = math.log(left_hz), math.log(right_hz)
    ratio = (math.sqrt(5.0) - 1.0) / 2.0
    x1 = right - ratio * (right - left)
    x2 = left + ratio * (right - left)
    y1, y2 = magnitude(math.exp(x1)), magnitude(math.exp(x2))
    for _ in range(iterations):
        if y1 < y2:
            left, x1, y1 = x1, x2, y2
            x2 = left + ratio * (right - left)
            y2 = magnitude(math.exp(x2))
        else:
            right, x2, y2 = x2, x1, y1
            x1 = right - ratio * (right - left)
            y1 = magnitude(math.exp(x1))
    candidates = [(math.exp(x1), y1), (math.exp(x2), y2),
                  (math.exp(left), magnitude(math.exp(left))),
                  (math.exp(right), magnitude(math.exp(right)))]
    return max(candidates, key=lambda item: item[1])


def peak_search(settings, valid_low, valid_high, impedance, target):
    obj(settings, "peak_search")
    low = number(settings.get("min_hz"), "peak_search.min_hz")
    high = number(settings.get("max_hz"), "peak_search.max_hz")
    if low >= high:
        raise ValueError("peak_search.min_hz must be less than peak_search.max_hz")
    if low < valid_low or high > valid_high:
        raise ValueError("peak_search range must stay inside the declared valid band")
    points_per_decade = positive_integer(settings.get("points_per_decade"),
                                         "peak_search.points_per_decade")
    iterations = positive_integer(settings.get("refinement_iterations"),
                                   "peak_search.refinement_iterations")
    intervals = max(1, math.ceil(math.log10(high / low) * points_per_decade))
    if intervals > 1000000:
        raise ValueError("peak_search requests more than 1000000 initial intervals")
    log_low, log_high = math.log(low), math.log(high)
    frequencies = [math.exp(log_low + (log_high - log_low) * index / intervals)
                   for index in range(intervals + 1)]
    frequencies[0], frequencies[-1] = low, high
    magnitudes = [abs(impedance(frequency)) for frequency in frequencies]
    candidates = [(frequencies[0], magnitudes[0]), (frequencies[-1], magnitudes[-1])]
    for index in range(1, len(frequencies) - 1):
        if magnitudes[index] >= magnitudes[index - 1] and magnitudes[index] >= magnitudes[index + 1]:
            candidates.append(refine_log_peak(frequencies[index - 1], frequencies[index + 1],
                                              lambda frequency: abs(impedance(frequency)), iterations))
    frequency, _ = max(candidates, key=lambda item: item[1])
    result = impedance_record(frequency, impedance(frequency))
    if target is not None:
        result["above_supplied_target"] = result["z_magnitude_ohm"] > target
    return {
        "classification": "bounded_lumped_peak_search_only",
        "settings": {"min_hz": low, "max_hz": high,
                     "points_per_decade": points_per_decade,
                     "refinement_iterations": iterations},
        "initial_grid_points": len(frequencies),
        "local_peak_brackets": max(0, len(candidates) - 2),
        "peak": result,
        "warning": "Dense log scan plus local refinement of the supplied lumped model; not proof of a global physical PDN maximum or model completeness.",
    }


def network(data):
    obj(data, "input")
    conditions = text_field(data.get("conditions"), "conditions")
    low, high = band(data)
    frequencies = checked_frequencies(data.get("frequencies_hz"), low, high)
    raw_branches = data.get("branches")
    if not isinstance(raw_branches, list) or not raw_branches:
        raise ValueError("branches must be a nonempty list")
    branches, seen = [], set()
    for branch in raw_branches:
        obj(branch, "branch")
        identity = text_field(branch.get("id"), "branch.id")
        if identity in seen:
            raise ValueError("branch IDs must be unique")
        seen.add(identity)
        count = branch.get("count", 1)
        if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
            raise ValueError("branch.count must be a positive integer")
        # Positive resistance avoids singular ideal lossless resonances.
        r = number(branch.get("r_ohm"), identity + ".r_ohm")
        l = number(branch.get("l_h"), identity + ".l_h", zero=True)
        if "c_f" not in branch:
            raise ValueError("branch.c_f is required; use null for an RL branch")
        c = None if branch["c_f"] is None else number(branch["c_f"], identity + ".c_f")
        branches.append((count, r, l, c))
    common = obj(data.get("common_series", {"r_ohm": 0, "l_h": 0}), "common_series")
    common_r = number(common.get("r_ohm"), "common_series.r_ohm", zero=True)
    common_l = number(common.get("l_h"), "common_series.l_h", zero=True)
    target = number(data["target_ohm"], "target_ohm") if "target_ohm" in data else None
    observation_port = (text_field(data["observation_port"], "observation_port")
                        if "observation_port" in data else None)
    corner_id = text_field(data["corner_id"], "corner_id") if "corner_id" in data else None
    rows = []
    for frequency in frequencies:
        z = model_impedance(frequency, branches, common_r, common_l)
        row = impedance_record(frequency, z)
        if target is not None:
            row["above_supplied_target"] = abs(z) > target
        rows.append(row)
    result = {
        "classification": "lumped_screening_only", "conditions": conditions,
        "valid_min_hz": low, "valid_max_hz": high, "target_ohm": target,
        "observation_port": observation_port, "corner_id": corner_id,
        "topology": "common series R+L, then parallel series RLC/RL branches",
        "samples": rows, "sampled_peak": max(rows, key=lambda row: row["z_magnitude_ohm"]),
        "warning": "Finite sampled lumped network only; peaks may lie between samples. "
                   "No distributed planes, mutual coupling, regulator loop, nonlinear ferrite, "
                   "package/die or transient behavior unless validly represented by supplied elements. "
                   "The declared validity band and conditions are user assertions, not validated here.",
    }
    if "peak_search" in data:
        result["searched_peak"] = peak_search(
            data["peak_search"], low, high,
            lambda frequency: model_impedance(frequency, branches, common_r, common_l), target)
    return result


def shunt_impedance(s21, reference_ohm):
    reference_ohm = number(reference_ohm, "reference_ohm")
    if not (math.isfinite(s21.real) and math.isfinite(s21.imag)):
        raise ValueError("S21 real and imaginary values must be finite")
    if abs(1 - s21) < 1e-12:
        raise ValueError("S21 is singular or numerically too close to 1")
    return reference_ohm * 0.5 * s21 / (1 - s21)


def convert(rows, metadata):
    obj(metadata, "metadata")
    if metadata.get("topology") != "two_port_shunt_through":
        raise ValueError("only two_port_shunt_through topology is supported, not series or reflection")
    reference = number(metadata.get("reference_ohm"), "reference_ohm")
    low, high = band(metadata)
    for key in ("calibration", "reference_plane", "fixture", "dut_state"):
        text_field(metadata.get(key), key)
    if not rows:
        raise ValueError("CSV must contain complex S21 samples")
    samples = []
    for row in rows:
        try:
            frequency = float(row["frequency_hz"])
            s21 = complex(float(row["s21_real"]), float(row["s21_imag"]))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("CSV requires frequency_hz,s21_real,s21_imag in linear complex units") from exc
        record = impedance_record(frequency, shunt_impedance(s21, reference))
        record["near_unity_sensitive"] = abs(1 - s21) < 0.01
        samples.append(record)
    checked_frequencies([s["frequency_hz"] for s in samples], low, high)
    return {
        "classification": "converted_not_validated", "metadata": metadata, "samples": samples,
        "formula": "Z = (Z0/2) * S21 / (1-S21), equal real port reference impedances",
        "warning": "Algebraic conversion only. Metadata are user assertions, not calibration proof. "
                   "Check topology, calibration/de-embedding, equal port references, fixture, DC "
                   "protection, ground loops, dynamic range and uncertainty. No instrument is controlled.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    model = commands.add_parser("network", help="sum complex RLC/RL branch admittances")
    model.add_argument("input", type=Path)
    shunt = commands.add_parser("shunt-s21", help="convert complex linear S21 CSV; not a Touchstone parser")
    shunt.add_argument("input", type=Path)
    shunt.add_argument("--metadata", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "network":
            result = network(json.loads(args.input.read_text(encoding="utf-8")))
        else:
            metadata = json.loads(args.metadata.read_text(encoding="utf-8"))
            with args.input.open(newline="", encoding="utf-8") as source:
                result = convert(list(csv.DictReader(source)), metadata)
        output = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    except (OSError, ValueError, OverflowError, ZeroDivisionError, csv.Error) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
