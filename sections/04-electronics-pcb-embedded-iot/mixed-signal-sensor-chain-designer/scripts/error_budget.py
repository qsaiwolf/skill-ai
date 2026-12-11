#!/usr/bin/env python3
"""Combine mixed-signal error terms from a JSON array."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms_json", type=Path, help='Array with name, magnitude, and combination: rss or worst_case')
    parser.add_argument("--requirement", type=float, help="Optional maximum total error in the same units")
    args = parser.parse_args()
    terms = json.loads(args.terms_json.read_text())
    if not isinstance(terms, list) or not terms:
        parser.error("terms_json must contain a nonempty array")
    rss_sq = 0.0
    worst = 0.0
    normalized = []
    for index, term in enumerate(terms):
        try:
            name = str(term["name"])
            magnitude = abs(float(term["magnitude"]))
            combination = str(term["combination"])
        except (KeyError, TypeError, ValueError) as exc:
            parser.error(f"invalid term at index {index}: {exc}")
        if combination == "rss":
            rss_sq += magnitude * magnitude
        elif combination == "worst_case":
            worst += magnitude
        else:
            parser.error(f"term {name!r} combination must be rss or worst_case")
        normalized.append({"name": name, "magnitude": magnitude, "combination": combination})
    rss = math.sqrt(rss_sq)
    total = worst + rss
    output = {"rss_subtotal": rss, "worst_case_subtotal": worst, "combined_total": total,
              "terms": normalized, "combination_model": "worst_case_sum_plus_rss_of_independent_terms"}
    if args.requirement is not None:
        if args.requirement <= 0:
            parser.error("requirement must be positive")
        output.update({"requirement": args.requirement, "margin": args.requirement - total,
                       "screening_pass": total <= args.requirement})
    output["warning"] = "Use common units and justify independence, distributions, drift, temperature, and calibration residuals."
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
