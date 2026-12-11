#!/usr/bin/env python3
"""Deterministic electronics, RC/LC, IPC-2221 PCB trace, thermal, and I2C pull-up calculator."""
import argparse
import json
import math


def calc_rc(r_ohm: float, c_uf: float) -> dict:
    if r_ohm <= 0 or c_uf <= 0:
        raise ValueError("R and C must be positive.")
    c_f = c_uf * 1e-6
    fc = 1.0 / (2.0 * math.pi * r_ohm * c_f)
    tau_ms = r_ohm * c_f * 1000.0
    return {"cutoff_hz": round(fc, 3), "time_constant_ms": round(tau_ms, 4)}


def calc_ipc2221(current_a: float, copper_oz: float = 1.0, temp_rise_c: float = 10.0, layer: str = "external") -> dict:
    if min(current_a, copper_oz, temp_rise_c) <= 0 or layer not in ("external", "internal"):
        raise ValueError("Invalid IPC-2221 inputs.")
    k = 0.048 if layer == "external" else 0.024
    area_mil2 = (current_a / (k * (temp_rise_c ** 0.44))) ** (1.0 / 0.725)
    thickness_mil = copper_oz * 1.37
    width_mil = area_mil2 / thickness_mil
    width_mm = width_mil * 0.0254
    return {
        "current_A": current_a,
        "copper_oz": copper_oz,
        "temp_rise_C": temp_rise_c,
        "layer": layer,
        "min_width_mil": round(width_mil, 2),
        "min_width_mm": round(width_mm, 3),
    }


def calc_thermal(ta_c: float, power_w: float, rja_c_per_w: float, tj_max_c: float = 125.0) -> dict:
    if power_w < 0 or rja_c_per_w <= 0:
        raise ValueError("Invalid thermal parameters.")
    tj = ta_c + power_w * rja_c_per_w
    return {
        "ambient_C": ta_c,
        "power_W": power_w,
        "r_theta_JA": rja_c_per_w,
        "junction_temp_C": round(tj, 2),
        "margin_to_tj_max_C": round(tj_max_c - tj, 2),
        "within_limit": tj <= tj_max_c,
    }


def calc_i2c_pullup(vdd: float, cbus_pf: float, mode: str = "fast") -> dict:
    if vdd <= 0 or cbus_pf <= 0:
        raise ValueError("Vdd and Cbus must be positive.")
    # Standard (100kHz): tr_max=1000ns, Fast (400kHz): tr_max=300ns, Fast+ (1MHz): tr_max=120ns
    specs = {"standard": (1000e-9, 0.003), "fast": (300e-9, 0.003), "fast_plus": (120e-9, 0.020)}
    tr_max, iol = specs[mode]
    vol_max = 0.4
    rp_min = (vdd - vol_max) / iol
    rp_max = tr_max / (0.8473 * (cbus_pf * 1e-12))
    return {
        "mode": mode,
        "vdd_V": vdd,
        "cbus_pF": cbus_pf,
        "rp_min_ohm": round(rp_min, 1),
        "rp_max_ohm": round(rp_max, 1),
        "recommended_ohm": round(math.sqrt(rp_min * rp_max), 0) if rp_max > rp_min else None,
    }


def main():
    p = argparse.ArgumentParser(description="Electronics & PCB Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    rc = sub.add_parser("rc")
    rc.add_argument("--r-ohm", type=float, required=True)
    rc.add_argument("--c-uf", type=float, required=True)

    ip = sub.add_parser("ipc2221")
    ip.add_argument("--current", type=float, required=True)
    ip.add_argument("--oz", type=float, default=1.0)
    ip.add_argument("--temp-rise-c", type=float, default=10.0)
    ip.add_argument("--layer", choices=["external", "internal"], default="external")

    th = sub.add_parser("thermal")
    th.add_argument("--ta-c", type=float, required=True)
    th.add_argument("--power-w", type=float, required=True)
    th.add_argument("--rja", type=float, required=True)
    th.add_argument("--tj-max", type=float, default=125.0)

    i2c = sub.add_parser("i2c")
    i2c.add_argument("--vdd", type=float, required=True)
    i2c.add_argument("--cbus-pf", type=float, required=True)
    i2c.add_argument("--mode", choices=["standard", "fast", "fast_plus"], default="fast")

    args = p.parse_args()
    if args.cmd == "rc":
        res = calc_rc(args.r_ohm, args.c_uf)
    elif args.cmd == "ipc2221":
        res = calc_ipc2221(args.current, args.oz, args.temp_rise_c, args.layer)
    elif args.cmd == "thermal":
        res = calc_thermal(args.ta_c, args.power_w, args.rja, args.tj_max)
    elif args.cmd == "i2c":
        res = calc_i2c_pullup(args.vdd, args.cbus_pf, args.mode)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
