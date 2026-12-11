#!/usr/bin/env python3
"""Deterministic civil engineering footing, Manning channel, and concrete calculator."""
import argparse
import json


def calc_footing(load_kn: float, b_m: float, l_m: float, qa_kpa: float) -> dict:
    if min(load_kn, b_m, l_m, qa_kpa) <= 0:
        raise ValueError("All inputs must be positive.")
    area = b_m * l_m
    q_act = load_kn / area
    return {
        "area_m2": round(area, 3),
        "bearing_pressure_kPa": round(q_act, 2),
        "allowable_qa_kPa": qa_kpa,
        "utilization_pct": round((q_act / qa_kpa) * 100.0, 1),
        "passes_bearing": q_act <= qa_kpa,
    }


def calc_manning_rect(width_m: float, depth_m: float, slope: float, n: float = 0.013) -> dict:
    if min(width_m, depth_m, slope, n) <= 0:
        raise ValueError("Channel parameters must be positive.")
    area = width_m * depth_m
    pw = width_m + 2.0 * depth_m
    rh = area / pw
    v = (1.0 / n) * (rh ** (2.0 / 3.0)) * (slope ** 0.5)
    q = area * v
    return {
        "area_m2": round(area, 4),
        "hydraulic_radius_m": round(rh, 4),
        "velocity_ms": round(v, 3),
        "discharge_m3s": round(q, 4),
        "discharge_Ls": round(q * 1000.0, 1),
    }


def calc_concrete(l_m: float, w_m: float, h_m: float, waste_pct: float = 8.0) -> dict:
    if min(l_m, w_m, h_m) <= 0 or waste_pct < 0:
        raise ValueError("Invalid dimensions.")
    net_m3 = l_m * w_m * h_m
    gross_m3 = net_m3 * (1.0 + waste_pct / 100.0)
    return {
        "net_volume_m3": round(net_m3, 3),
        "gross_volume_m3": round(gross_m3, 3),
        "est_mass_tonnes": round(gross_m3 * 2.4, 2),
    }


def main():
    p = argparse.ArgumentParser(description="Civil Engineering Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("footing")
    f.add_argument("--load-kn", type=float, required=True)
    f.add_argument("--b-m", type=float, required=True)
    f.add_argument("--l-m", type=float, required=True)
    f.add_argument("--qa-kpa", type=float, required=True)

    m = sub.add_parser("manning")
    m.add_argument("--width-m", type=float, required=True)
    m.add_argument("--depth-m", type=float, required=True)
    m.add_argument("--slope", type=float, required=True)
    m.add_argument("--n", type=float, default=0.013)

    c = sub.add_parser("concrete")
    c.add_argument("--l-m", type=float, required=True)
    c.add_argument("--w-m", type=float, required=True)
    c.add_argument("--h-m", type=float, required=True)
    c.add_argument("--waste-pct", type=float, default=8.0)

    args = p.parse_args()
    if args.cmd == "footing":
        res = calc_footing(args.load_kn, args.b_m, args.l_m, args.qa_kpa)
    elif args.cmd == "manning":
        res = calc_manning_rect(args.width_m, args.depth_m, args.slope, args.n)
    elif args.cmd == "concrete":
        res = calc_concrete(args.l_m, args.w_m, args.h_m, args.waste_pct)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
