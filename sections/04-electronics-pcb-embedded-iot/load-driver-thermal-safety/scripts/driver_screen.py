#!/usr/bin/env python3
"""Screen MOSFET losses or inductive load energy and decay."""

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
    mos = sub.add_parser("mosfet")
    mos.add_argument("--current-rms-a", required=True, type=nonnegative)
    mos.add_argument("--rds-on-ohm", required=True, type=positive)
    mos.add_argument("--duty", required=True, type=float)
    mos.add_argument("--switch-v", required=True, type=nonnegative)
    mos.add_argument("--switch-i-a", required=True, type=nonnegative)
    mos.add_argument("--tr-ns", required=True, type=nonnegative)
    mos.add_argument("--tf-ns", required=True, type=nonnegative)
    mos.add_argument("--frequency-hz", required=True, type=nonnegative)
    mos.add_argument("--theta-ja-c-per-w", required=True, type=positive)
    mos.add_argument("--ambient-c", required=True, type=float)
    ind = sub.add_parser("inductor")
    ind.add_argument("--inductance-h", required=True, type=positive)
    ind.add_argument("--current-a", required=True, type=nonnegative)
    ind.add_argument("--clamp-v", required=True, type=positive, help="Approximate voltage forcing current decay")
    args = parser.parse_args()

    if args.command == "mosfet":
        if not 0 <= args.duty <= 1:
            parser.error("duty must be between 0 and 1")
        conduction = args.current_rms_a ** 2 * args.rds_on_ohm * args.duty
        switching = 0.5 * args.switch_v * args.switch_i_a * (args.tr_ns + args.tf_ns) * 1e-9 * args.frequency_hz
        total = conduction + switching
        payload = {"conduction_loss_w": conduction, "switching_overlap_loss_w": switching,
                   "screened_total_loss_w": total, "junction_rise_c": total * args.theta_ja_c_per_w,
                   "estimated_junction_c": args.ambient_c + total * args.theta_ja_c_per_w,
                   "warning": "Add gate-drive, diode/recovery, output-capacitance, shunt, dead-time, temperature, SOA, and transient losses."}
    else:
        energy = 0.5 * args.inductance_h * args.current_a ** 2
        decay_s = args.inductance_h * args.current_a / args.clamp_v
        payload = {"stored_energy_j": energy, "ideal_constant_voltage_decay_s": decay_s,
                   "warning": "Use the real nonlinear clamp/load circuit and verify device pulse, repetitive energy, release time, and EMI."}
    payload["classification"] = "screening_only"
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
