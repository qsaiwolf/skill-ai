#!/usr/bin/env python3
"""Estimate battery runtime from a JSON list of load states."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def fraction(value: str) -> float:
    number = float(value)
    if not 0 < number <= 1:
        raise argparse.ArgumentTypeError("value must be in (0, 1]")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("states_json", type=Path, help='JSON array with name, current_ma, and duty_fraction')
    parser.add_argument("--capacity-mah", required=True, type=positive)
    parser.add_argument("--usable-capacity-factor", type=fraction, default=1.0)
    parser.add_argument("--conversion-efficiency", type=fraction, default=1.0)
    parser.add_argument("--always-on-ma", type=float, default=0.0)
    args = parser.parse_args()
    if args.always_on_ma < 0:
        parser.error("always-on-ma must be nonnegative")

    states = json.loads(args.states_json.read_text())
    if not isinstance(states, list) or not states:
        parser.error("states_json must contain a nonempty JSON array")
    duty_sum = 0.0
    contributions = []
    average_ma = args.always_on_ma
    for index, state in enumerate(states):
        try:
            name = str(state["name"])
            current_ma = float(state["current_ma"])
            duty = float(state["duty_fraction"])
        except (KeyError, TypeError, ValueError) as exc:
            parser.error(f"invalid state at index {index}: {exc}")
        if current_ma < 0 or duty < 0 or duty > 1:
            parser.error(f"state {name!r} has invalid current or duty")
        duty_sum += duty
        contribution = current_ma * duty
        average_ma += contribution
        contributions.append({"name": name, "average_contribution_ma": contribution})
    if duty_sum > 1.000001:
        parser.error("mutually exclusive state duty fractions sum to more than 1")
    source_average_ma = average_ma / args.conversion_efficiency
    usable_mah = args.capacity_mah * args.usable_capacity_factor
    runtime_h = usable_mah / source_average_ma if source_average_ma else None
    print(json.dumps({
        "load_average_ma": average_ma,
        "source_average_ma": source_average_ma,
        "usable_capacity_mah": usable_mah,
        "estimated_runtime_h": runtime_h,
        "state_contributions": contributions,
        "classification": "screening_only",
        "warning": "Validate discharge curves, voltage window, pulse droop, temperature, aging, quiescent current, and efficiency versus voltage/load.",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
