#!/usr/bin/env python3
"""Read-only audit of a conservative full-matrix Touchstone S-parameter subset."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re


UNIT_SCALE = {"HZ": 1.0, "KHZ": 1e3, "MHZ": 1e6, "GHZ": 1e9}
FORMATS = {"RI", "MA", "DB"}
MAX_PORTS = 64
SUPPORTED_KEYWORDS = {
    "version", "number of ports", "number of frequencies", "reference",
    "matrix format", "two-port data order", "network data", "end",
    "begin information", "end information", "mixed-mode order",
    "number of noise frequencies", "noise data",
}


def finite(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return float(value)


def positive(value, name, *, zero=False):
    result = finite(value, name)
    if result < 0 if zero else result <= 0:
        raise ValueError(f"{name} must be {'nonnegative' if zero else 'positive'}")
    return result


def integer_text(value, name):
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if number <= 0 or str(number) != str(value).strip():
        raise ValueError(f"{name} must be a positive integer")
    return number


def numeric_tokens(text, context):
    tokens = []
    for raw in text.split():
        try:
            value = float(raw.replace("D", "E").replace("d", "e"))
        except ValueError as exc:
            raise ValueError(f"non-numeric token in {context}: {raw}") from exc
        if not math.isfinite(value):
            raise ValueError(f"non-finite token in {context}: {raw}")
        tokens.append(value)
    return tokens


def extension_ports(path):
    match = re.search(r"\.s(\d+)p$", path.name, re.IGNORECASE)
    return int(match.group(1)) if match else None


def parse_option(text):
    tokens = text[1:].split()
    if len(tokens) < 5:
        raise ValueError("option line must explicitly declare unit, S, format, R and reference")
    unit, parameter, data_format = (token.upper() for token in tokens[:3])
    if unit not in UNIT_SCALE:
        raise ValueError(f"unsupported frequency unit: {unit}")
    if parameter != "S":
        raise ValueError("only S-parameter Touchstone data are supported")
    if data_format not in FORMATS:
        raise ValueError(f"unsupported data format: {data_format}")
    try:
        r_index = [token.upper() for token in tokens].index("R")
        reference = positive(float(tokens[r_index + 1]), "option reference_ohm")
    except (ValueError, IndexError) as exc:
        if isinstance(exc, ValueError) and str(exc).startswith("option reference"):
            raise
        raise ValueError("option line must explicitly include R and a positive real reference") from exc
    if r_index + 2 != len(tokens):
        raise ValueError("unsupported extra option-line tokens")
    return unit, data_format, reference


def complex_value(first, second, data_format):
    if data_format == "RI":
        return complex(first, second)
    magnitude = first if data_format == "MA" else 10.0 ** (first / 20.0)
    angle = math.radians(second)
    return magnitude * complex(math.cos(angle), math.sin(angle))


def parse_touchstone(path):
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("Touchstone file must be UTF-8/ASCII text") from exc

    option = None
    version = "1.0"
    declared_ports = None
    declared_frequencies = None
    references = []
    matrix_format = "FULL"
    two_port_order = "21_12"
    mixed_mode_order = []
    data_tokens = []
    section = "legacy_data"
    has_keywords = False
    in_information = False
    saw_network_data = False
    saw_end = False
    noise_data_present = False

    for line_number, original in enumerate(text.splitlines(), start=1):
        line = original.split("!", 1)[0].strip()
        if not line:
            continue
        if in_information and not re.match(r"^\[\s*end information\s*\]", line, re.IGNORECASE):
            continue
        if line.startswith("["):
            match = re.match(r"^\[([^]]+)\]\s*(.*)$", line)
            if not match:
                raise ValueError(f"malformed keyword on line {line_number}")
            has_keywords = True
            key = " ".join(match.group(1).lower().split())
            value = match.group(2).strip()
            if key not in SUPPORTED_KEYWORDS:
                raise ValueError(f"unsupported Touchstone keyword [{match.group(1)}]")
            if key == "begin information":
                in_information = True
                section = "information"
            elif key == "end information":
                in_information = False
                section = "metadata"
            elif key == "version":
                if not value:
                    raise ValueError("[Version] must not be empty")
                version = value
                section = "metadata"
            elif key == "number of ports":
                declared_ports = integer_text(value, "[Number of Ports]")
                section = "metadata"
            elif key == "number of frequencies":
                declared_frequencies = integer_text(value, "[Number of Frequencies]")
                section = "metadata"
            elif key == "reference":
                references.extend(numeric_tokens(value, "[Reference]"))
                section = "reference"
            elif key == "matrix format":
                matrix_format = value.upper()
                section = "metadata"
            elif key == "two-port data order":
                two_port_order = value.upper()
                section = "metadata"
            elif key == "mixed-mode order":
                mixed_mode_order.extend(value.split())
                section = "mixed_mode"
            elif key == "network data":
                saw_network_data = True
                section = "network"
                if value:
                    data_tokens.extend(numeric_tokens(value, "[Network Data]"))
            elif key in ("number of noise frequencies", "noise data"):
                noise_data_present = True
                section = "noise"
            elif key == "end":
                saw_end = True
                section = "ended"
            continue
        if line.startswith("#"):
            if option is not None:
                raise ValueError("multiple option lines are not supported")
            option = parse_option(line)
            continue
        if section == "reference":
            references.extend(numeric_tokens(line, "[Reference]"))
        elif section == "mixed_mode":
            mixed_mode_order.extend(line.split())
        elif section == "network" or (not has_keywords and section == "legacy_data"):
            data_tokens.extend(numeric_tokens(line, "network data"))
        elif section in ("noise", "ended", "metadata"):
            if section == "metadata":
                raise ValueError(f"numeric data outside [Network Data] on line {line_number}")
        else:
            raise ValueError(f"unsupported content on line {line_number}")

    if option is None:
        raise ValueError("an explicit Touchstone option line is required")
    if has_keywords and not saw_network_data:
        raise ValueError("Touchstone 2 input requires [Network Data]")
    if has_keywords and not saw_end:
        raise ValueError("Touchstone 2 input requires [End]")
    if matrix_format != "FULL":
        raise ValueError("only full Touchstone matrices are supported")
    if two_port_order not in ("21_12", "12_21"):
        raise ValueError("unsupported [Two-Port Data Order]")

    suffix_ports = extension_ports(path)
    ports = declared_ports or suffix_ports
    if ports is None:
        raise ValueError("port count requires an .sNp extension or [Number of Ports]")
    if ports > MAX_PORTS:
        raise ValueError(f"port count exceeds this bounded helper's {MAX_PORTS}-port limit")
    if suffix_ports is not None and declared_ports is not None and suffix_ports != declared_ports:
        raise ValueError("file extension and [Number of Ports] disagree")
    if references and len(references) != ports:
        raise ValueError("[Reference] must supply exactly one positive real value per port")
    unit, data_format, option_reference = option
    port_references = references or [option_reference] * ports
    port_references = [positive(value, f"reference[{index}]")
                       for index, value in enumerate(port_references, start=1)]

    values_per_point = 1 + 2 * ports * ports
    if not data_tokens or len(data_tokens) % values_per_point:
        raise ValueError("network numeric count does not match a full matrix")
    frequencies = []
    matrices = []
    for offset in range(0, len(data_tokens), values_per_point):
        point = data_tokens[offset:offset + values_per_point]
        frequency = positive(point[0] * UNIT_SCALE[unit], "frequency_hz", zero=True)
        values = [complex_value(point[index], point[index + 1], data_format)
                  for index in range(1, len(point), 2)]
        matrix = [[0j for _ in range(ports)] for _ in range(ports)]
        if ports == 2 and two_port_order == "12_21":
            order = [(0, 0), (0, 1), (1, 0), (1, 1)]
        else:
            order = [(row, column) for column in range(ports) for row in range(ports)]
        for (row, column), value in zip(order, values):
            matrix[row][column] = value
        frequencies.append(frequency)
        matrices.append(matrix)
    if any(current <= previous for previous, current in zip(frequencies, frequencies[1:])):
        raise ValueError("frequencies must be strictly increasing with no duplicates")
    if declared_frequencies is not None and declared_frequencies != len(frequencies):
        raise ValueError("[Number of Frequencies] does not match parsed network data")

    steps = [current - previous for previous, current in zip(frequencies, frequencies[1:])]
    uniform = bool(steps) and all(math.isclose(step, steps[0], rel_tol=1e-9, abs_tol=1e-18)
                                  for step in steps[1:])
    return {
        "raw_sha256": hashlib.sha256(raw).hexdigest(),
        "byte_count": len(raw),
        "version": version,
        "ports": ports,
        "declared_frequencies": declared_frequencies,
        "frequency_unit": unit,
        "data_format": data_format,
        "angle_unit": "degrees",
        "reference_ohm_by_port": port_references,
        "matrix_format": matrix_format,
        "two_port_data_order": two_port_order if ports == 2 else None,
        "mixed_mode_order": mixed_mode_order,
        "noise_data_present_but_not_parsed": noise_data_present,
        "frequencies": frequencies,
        "matrices": matrices,
        "grid": {
            "count": len(frequencies),
            "min_hz": frequencies[0],
            "max_hz": frequencies[-1],
            "includes_dc": frequencies[0] == 0,
            "uniform_spacing": uniform,
            "min_step_hz": min(steps) if steps else None,
            "max_step_hz": max(steps) if steps else None,
        },
    }


def load_metadata(path, ports):
    if path is None:
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("metadata must be a JSON object")
    for key in ("source", "revision", "reference_planes", "intended_use"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"metadata.{key} must be a nonempty string")
    if not isinstance(data.get("expected_reciprocal"), bool):
        raise ValueError("metadata.expected_reciprocal must be true or false")
    raw_ports = data.get("ports")
    if not isinstance(raw_ports, list) or len(raw_ports) != ports:
        raise ValueError("metadata.ports must map every network port exactly once")
    seen = set()
    for item in raw_ports:
        if not isinstance(item, dict):
            raise ValueError("each metadata port must be an object")
        number = item.get("number")
        name = item.get("name")
        if isinstance(number, bool) or not isinstance(number, int) or number < 1 or number > ports:
            raise ValueError("metadata port numbers must be integers within the file port count")
        if number in seen or not isinstance(name, str) or not name.strip():
            raise ValueError("metadata port numbers must be unique and names nonempty")
        seen.add(number)
    for key in ("intended_min_hz", "intended_max_hz"):
        if key in data:
            data[key] = positive(data[key], f"metadata.{key}", zero=True)
    if ("intended_min_hz" in data and "intended_max_hz" in data
            and data["intended_min_hz"] > data["intended_max_hz"]):
        raise ValueError("metadata intended frequency range is reversed")
    if data["expected_reciprocal"]:
        data["reciprocity_tolerance"] = positive(
            data.get("reciprocity_tolerance"), "metadata.reciprocity_tolerance", zero=True)
    return data


def db20(magnitude):
    return None if magnitude == 0 else 20.0 * math.log10(magnitude)


def term_summaries(parsed):
    result = []
    for row in range(parsed["ports"]):
        for column in range(parsed["ports"]):
            magnitudes = [abs(matrix[row][column]) for matrix in parsed["matrices"]]
            result.append({
                "term": f"S[{row + 1},{column + 1}]",
                "min_magnitude": min(magnitudes),
                "max_magnitude": max(magnitudes),
                "min_db": db20(min(magnitudes)),
                "max_db": db20(max(magnitudes)),
            })
    return result


def reciprocity(parsed, tolerance):
    maximum = {"absolute_difference": 0.0, "frequency_hz": parsed["frequencies"][0],
               "terms": None}
    for index, matrix in enumerate(parsed["matrices"]):
        for row in range(parsed["ports"]):
            for column in range(row + 1, parsed["ports"]):
                difference = abs(matrix[row][column] - matrix[column][row])
                if difference > maximum["absolute_difference"]:
                    maximum = {"absolute_difference": difference,
                               "frequency_hz": parsed["frequencies"][index],
                               "terms": [f"S[{row + 1},{column + 1}]",
                                         f"S[{column + 1},{row + 1}]"]}
    maximum["supplied_tolerance"] = tolerance
    maximum["within_supplied_tolerance"] = maximum["absolute_difference"] <= tolerance
    maximum["classification"] = "declared_expectation_screen_only"
    return maximum


def audit(path, metadata_path=None):
    parsed = parse_touchstone(path)
    metadata = load_metadata(metadata_path, parsed["ports"])
    blockers = []
    warnings = []
    if metadata is None:
        blockers.append("missing metadata: physical port map, reference planes, source and intended use")
    else:
        intended_low = metadata.get("intended_min_hz")
        intended_high = metadata.get("intended_max_hz")
        if intended_low is not None and parsed["grid"]["min_hz"] > intended_low:
            blockers.append("network does not cover metadata.intended_min_hz")
        if intended_high is not None and parsed["grid"]["max_hz"] < intended_high:
            blockers.append("network does not cover metadata.intended_max_hz")
        mixed_definition = metadata.get("mixed_mode_definition")
        if (parsed["mixed_mode_order"]
                and (not isinstance(mixed_definition, str) or not mixed_definition.strip())):
            blockers.append("mixed-mode data require metadata.mixed_mode_definition")
    if not parsed["grid"]["includes_dc"]:
        warnings.append("no DC point; any low-pass time conversion needs explicit DC/low-frequency treatment")
    if not parsed["grid"]["uniform_spacing"]:
        warnings.append("frequency grid is not uniform; direct inverse transform requires a recorded resampling method")
    if parsed["noise_data_present_but_not_parsed"]:
        warnings.append("noise data are present but outside this helper's supported audit scope")

    frequency_grid = parsed["grid"]
    time_grid_screen = {
        "classification": "transform_grid_screen_only",
        "nominal_lowpass_sample_interval_s": (
            1.0 / (2.0 * frequency_grid["max_hz"]) if frequency_grid["max_hz"] > 0 else None),
        "nominal_periodic_time_window_s": (
            1.0 / frequency_grid["min_step_hz"]
            if frequency_grid["uniform_spacing"] and frequency_grid["min_step_hz"] else None),
        "warning": "Grid relationships only; not instrument, TDR spatial, eye or causal-model resolution.",
    }
    result = {
        "classification": "artifact_intake_only",
        "analysis_readiness": "blocked" if blockers else "intake_complete_not_validated",
        "source_file": path.name,
        "source_sha256": parsed["raw_sha256"],
        "byte_count": parsed["byte_count"],
        "touchstone": {key: parsed[key] for key in (
            "version", "ports", "declared_frequencies", "frequency_unit", "data_format",
            "angle_unit", "reference_ohm_by_port", "matrix_format", "two_port_data_order",
            "mixed_mode_order", "noise_data_present_but_not_parsed")},
        "frequency_grid": frequency_grid,
        "time_grid_screen": time_grid_screen,
        "metadata": metadata,
        "term_extrema": term_summaries(parsed),
        "blockers": blockers,
        "warnings": warnings,
        "limitations": [
            "No official Touchstone conformance, de-embedding, renormalization or data repair.",
            "No passivity, causality, mixed-mode transform, inverse transform or model-accuracy proof.",
            "Intake completion is not channel, PDN, EMC, measurement or fabrication acceptance.",
        ],
    }
    if metadata is not None and metadata["expected_reciprocal"]:
        result["reciprocity_screen"] = reciprocity(parsed, metadata["reciprocity_tolerance"])
        if not result["reciprocity_screen"]["within_supplied_tolerance"]:
            result["blockers"].append("declared reciprocity expectation exceeds supplied tolerance")
            result["analysis_readiness"] = "blocked"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Touchstone .sNp or supported Touchstone 2 file")
    parser.add_argument("--metadata", type=Path, help="JSON physical mapping and intended-use record")
    args = parser.parse_args()
    try:
        result = audit(args.input, args.metadata)
        output = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    except (OSError, ValueError, OverflowError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
