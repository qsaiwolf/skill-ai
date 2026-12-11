#!/usr/bin/env python3
"""Screen link throughput while keeping payload and line-rate assumptions explicit."""

import argparse
import json


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be greater than zero")
    return number


def nonnegative(value: str) -> float:
    number = float(value)
    if number < 0:
        raise argparse.ArgumentTypeError("value must be zero or greater")
    return number


def fraction_open_closed(value: str) -> float:
    number = float(value)
    if not 0 < number <= 1:
        raise argparse.ArgumentTypeError("value must be greater than zero and at most one")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Screen a serial or shared-link throughput budget."
    )
    parser.add_argument("--payload-bps", type=positive, required=True)
    parser.add_argument("--line-rate-bps", type=positive, required=True)
    parser.add_argument(
        "--encoding-efficiency",
        type=fraction_open_closed,
        default=1.0,
        help="Useful bits per encoded line bit, in (0, 1]",
    )
    parser.add_argument(
        "--protocol-efficiency",
        type=fraction_open_closed,
        default=1.0,
        help="Payload bits per protocol bit before retransmissions, in (0, 1]",
    )
    parser.add_argument(
        "--retry-overhead-fraction",
        type=nonnegative,
        default=0.0,
        help="Additional fractional traffic caused by retries, such as 0.05 for 5%%",
    )
    parser.add_argument(
        "--other-line-bps",
        type=nonnegative,
        default=0.0,
        help="Concurrent non-payload traffic already expressed as line bits/s",
    )
    parser.add_argument(
        "--max-utilization",
        type=fraction_open_closed,
        default=0.7,
        help="Design utilization ceiling, in (0, 1]",
    )
    args = parser.parse_args()

    base_line_bps = args.payload_bps / (
        args.encoding_efficiency * args.protocol_efficiency
    )
    required_line_bps = (
        base_line_bps * (1.0 + args.retry_overhead_fraction) + args.other_line_bps
    )
    utilization = required_line_bps / args.line_rate_bps
    budgeted_capacity_bps = args.line_rate_bps * args.max_utilization
    margin_bps = budgeted_capacity_bps - required_line_bps

    result = {
        "classification": "screening_only",
        "inputs": {
            "payload_bps": args.payload_bps,
            "line_rate_bps": args.line_rate_bps,
            "encoding_efficiency": args.encoding_efficiency,
            "protocol_efficiency": args.protocol_efficiency,
            "retry_overhead_fraction": args.retry_overhead_fraction,
            "other_line_bps": args.other_line_bps,
            "max_utilization": args.max_utilization,
        },
        "base_line_bps_before_retry_and_other": base_line_bps,
        "required_line_bps": required_line_bps,
        "line_utilization_fraction": utilization,
        "budgeted_capacity_bps": budgeted_capacity_bps,
        "budget_margin_bps": margin_bps,
        "screening_pass": margin_bps >= 0,
        "warning": (
            "Validate peak concurrency, arbitration, latency, burst buffering, framing, "
            "turnaround, error recovery, and device-specific limits."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
