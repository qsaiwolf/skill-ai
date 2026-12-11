#!/usr/bin/env python3
"""Small deterministic power-design screening calculations."""

from __future__ import annotations

import argparse
import json


def positive(value: str) -> float:
    number = float(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return number


def nonnegative(value: str) -> float:
    number = float(value)
    if number < 0:
        raise argparse.ArgumentTypeError("value must be nonnegative")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    ldo = sub.add_parser("ldo", help="screen LDO loss and junction temperature")
    ldo.add_argument("--vin-max-v", required=True, type=positive)
    ldo.add_argument("--vout-v", required=True, type=nonnegative)
    ldo.add_argument("--iout-a", required=True, type=nonnegative)
    ldo.add_argument("--theta-ja-c-per-w", required=True, type=positive)
    ldo.add_argument("--ambient-c", required=True, type=float)
    ldo.add_argument("--iq-a", type=nonnegative, default=0.0)
    pdn = sub.add_parser("pdn", help="calculate PDN target impedance")
    pdn.add_argument("--allowed-droop-v", required=True, type=positive)
    pdn.add_argument("--load-step-a", required=True, type=positive)
    args = parser.parse_args()

    if args.command == "ldo":
        if args.vout_v >= args.vin_max_v:
            parser.error("vout-v must be lower than vin-max-v for this loss screen")
        loss_w = (args.vin_max_v - args.vout_v) * args.iout_a + args.vin_max_v * args.iq_a
        rise_c = loss_w * args.theta_ja_c_per_w
        payload = {"command": "ldo", "power_loss_w": loss_w, "junction_rise_c": rise_c,
                   "estimated_junction_c": args.ambient_c + rise_c, "classification": "screening_only",
                   "warning": "Verify dropout, package/board thermal model, airflow, transient load, stability, and datasheet limits."}
    else:
        payload = {"command": "pdn", "target_impedance_ohm": args.allowed_droop_v / args.load_step_a,
                   "classification": "design_target",
                   "warning": "Compare the complete frequency-dependent PDN and transient response, not capacitance alone."}
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
