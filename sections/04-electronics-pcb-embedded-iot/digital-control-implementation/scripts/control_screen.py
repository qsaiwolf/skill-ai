#!/usr/bin/env python3
"""Deterministic screening calculations for embedded control timing and range."""

from __future__ import annotations

import argparse
import json


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    delay = sub.add_parser("delay-phase")
    delay.add_argument("--frequency-hz", required=True, type=positive)
    delay.add_argument("--delay-s", required=True, type=positive)
    sample = sub.add_parser("sampling")
    sample.add_argument("--sample-hz", required=True, type=positive)
    sample.add_argument("--loop-bandwidth-hz", required=True, type=positive)
    adc = sub.add_parser("converter")
    adc.add_argument("--span", required=True, type=positive)
    adc.add_argument("--bits", required=True, type=int)
    adc.add_argument("--required-resolution", type=positive)
    args = parser.parse_args()

    if args.command == "delay-phase":
        phase_deg = -360.0 * args.frequency_hz * args.delay_s
        payload = {"phase_lag_deg_unwrapped": phase_deg,
                   "cycles_of_delay": args.frequency_hz * args.delay_s,
                   "warning": "Combine with all plant, filter, converter, hold, and controller phase; this is delay only."}
    elif args.command == "sampling":
        ratio = args.sample_hz / args.loop_bandwidth_hz
        payload = {"samples_per_loop_bandwidth_cycle": ratio,
                   "warning": "No universal ratio proves stability; include delay, plant dynamics, filters, noise, and margin."}
    else:
        if args.bits <= 0 or args.bits > 64:
            parser.error("bits must be between 1 and 64")
        lsb = args.span / (2 ** args.bits)
        payload = {"ideal_lsb": lsb, "ideal_quantization_half_lsb": 0.5 * lsb,
                   "warning": "Resolution is not accuracy; include ENOB, noise, offset/gain, INL/DNL, reference, settling, and range."}
        if args.required_resolution is not None:
            payload["ideal_resolution_screening_pass"] = lsb <= args.required_resolution
            payload["ideal_resolution_margin"] = args.required_resolution - lsb
    payload["classification"] = "screening_only"
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
