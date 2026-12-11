#!/usr/bin/env python3
"""UI and signed differential-delay screening from supplied segment delays."""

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


def calculate(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    rate = number(data.get("symbol_rate_gbaud"), "symbol_rate_gbaud")
    ui = 1000.0 / rate
    segments = data.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError("segments must be a nonempty list in physical path order")
    totals_p, totals_n, deltas, rows, seen = [], [], [], [], set()
    for segment in segments:
        if not isinstance(segment, dict):
            raise ValueError("segment must be an object")
        identity = segment.get("id")
        if not isinstance(identity, str) or not identity.strip() or identity in seen:
            raise ValueError("segment IDs must be nonempty unique strings")
        seen.add(identity)
        p = number(segment.get("p_delay_ps"), identity + ".p_delay_ps", zero=True)
        n = number(segment.get("n_delay_ps"), identity + ".n_delay_ps", zero=True)
        totals_p.append(p)
        totals_n.append(n)
        deltas.append(p - n)
        rows.append({"id": identity, "segment_p_minus_n_ps": p - n,
                     "cumulative_p_minus_n_ps": math.fsum(deltas)})
    total = math.fsum(deltas)
    maximum_segment = max(abs(d) for d in deltas)
    maximum_cumulative = max(abs(r["cumulative_p_minus_n_ps"]) for r in rows)
    comparisons = {}
    for key, measured in (("max_total_skew_ps", abs(total)),
                          ("max_segment_skew_ps", maximum_segment),
                          ("max_cumulative_skew_ps", maximum_cumulative)):
        if key in data:
            limit = number(data[key], key, zero=True)
            comparisons[key] = {"limit_ps": limit, "observed_ps": measured,
                                "margin_ps": limit - measured,
                                "within_supplied_budget": measured <= limit}
    result = {
        "classification": "screening_only",
        "symbol_rate_gbaud": rate, "ui_ps": ui,
        "total_p_delay_ps": math.fsum(totals_p), "total_n_delay_ps": math.fsum(totals_n),
        "total_p_minus_n_ps": total, "absolute_total_skew_ui": abs(total) / ui,
        "max_absolute_segment_skew_ps": maximum_segment,
        "max_absolute_cumulative_skew_ps": maximum_cumulative,
        "segments": rows, "budget_comparisons": comparisons,
        "warning": "Symbol rate is not necessarily bit rate. Supplied delays and sampled segment "
                   "boundaries only; no extraction, continuous local-balance proof, eye, jitter, BER "
                   "or compliance result. End-point cancellation can conceal local imbalance.",
    }
    if "fastest_edge_ps" in data:
        edge = number(data["fastest_edge_ps"], "fastest_edge_ps")
        longest_leg = max(math.fsum(totals_p), math.fsum(totals_n))
        result["edge_delay_screen"] = {
            "fastest_edge_ps": edge,
            "longest_supplied_leg_delay_ps": longest_leg,
            "leg_delay_over_edge": longest_leg / edge,
            "two_delay_over_edge": 2.0 * longest_leg / edge,
            "classification": "screening_only",
            "warning": "Complete supplied one-way delay only. No universal threshold or model sufficiency is implied.",
        }
    if "analysis_frequency_ghz" in data:
        frequency = number(data["analysis_frequency_ghz"], "analysis_frequency_ghz")
        result["skew_phase_screen"] = {
            "analysis_frequency_ghz": frequency,
            "signed_total_skew_phase_deg": 0.36 * frequency * total,
            "classification": "screening_only",
            "warning": "Phase equivalent of supplied delay at one frequency; not a broadband mode-conversion result.",
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON delay budget; see references/helper-usage.md")
    args = parser.parse_args()
    try:
        result = calculate(json.loads(args.input.read_text(encoding="utf-8")))
        output = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)
    except (OSError, ValueError, OverflowError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
