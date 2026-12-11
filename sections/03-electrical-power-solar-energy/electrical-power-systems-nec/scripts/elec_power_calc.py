#!/usr/bin/env python3
"""Deterministic electrical power, voltage drop, PF correction, and solar/battery calculator."""
import argparse
import json
import math

CU_RHO_OHM_MM2_M = 0.0178  # Copper resistivity at ~20-30C
AL_RHO_OHM_MM2_M = 0.0282


def calc_current(phase: int, kw: float, voltage: float, pf: float = 0.85, eff: float = 1.0) -> dict:
    if phase not in (1, 3) or kw <= 0 or voltage <= 0 or not (0 < pf <= 1.0) or not (0 < eff <= 1.0):
        raise ValueError("Invalid power parameters.")
    p_in_w = (kw * 1000.0) / eff
    if phase == 1:
        i_a = p_in_w / (voltage * pf)
    else:
        i_a = p_in_w / (math.sqrt(3) * voltage * pf)
    kva = (p_in_w / pf) / 1000.0
    return {
        "phase": phase,
        "voltage_V": voltage,
        "input_kW": round(p_in_w / 1000.0, 3),
        "apparent_kVA": round(kva, 3),
        "current_A": round(i_a, 2),
        "min_continuous_ocpd_A": round(i_a * 1.25, 2),
    }


def calc_vdrop(phase: int, current_a: float, length_m: float, voltage: float, area_mm2: float, material: str = "copper") -> dict:
    if phase not in (1, 3) or min(current_a, length_m, voltage, area_mm2) <= 0:
        raise ValueError("Invalid voltage-drop parameters.")
    rho = CU_RHO_OHM_MM2_M if material == "copper" else AL_RHO_OHM_MM2_M
    r_total = (rho * length_m) / area_mm2
    factor = 2.0 if phase == 1 else math.sqrt(3)
    dv = factor * current_a * r_total
    pct = (dv / voltage) * 100.0
    return {
        "phase": phase,
        "material": material,
        "area_mm2": area_mm2,
        "length_m": length_m,
        "voltage_drop_V": round(dv, 3),
        "voltage_drop_pct": round(pct, 2),
        "passes_3pct_branch": pct <= 3.0,
        "passes_5pct_total": pct <= 5.0,
    }


def calc_pf_correction(kw: float, pf_old: float, pf_new: float) -> dict:
    if kw <= 0 or not (0 < pf_old < pf_new <= 1.0):
        raise ValueError("Require 0 < pf_old < pf_new <= 1.0 and kw > 0.")
    phi1 = math.acos(pf_old)
    phi2 = math.acos(pf_new)
    q_kvar = kw * (math.tan(phi1) - math.tan(phi2))
    return {
        "real_power_kW": kw,
        "pf_old": pf_old,
        "pf_new": pf_new,
        "required_capacitor_kVAR": round(q_kvar, 2),
        "apparent_kVA_before": round(kw / pf_old, 2),
        "apparent_kVA_after": round(kw / pf_new, 2),
    }


def calc_solar_battery(daily_wh: float, psh: float, sys_v: float, days: float = 1.0, dod: float = 0.8, eff_pv: float = 0.78, eff_inv: float = 0.9) -> dict:
    if min(daily_wh, psh, sys_v, days, dod, eff_pv, eff_inv) <= 0:
        raise ValueError("Solar parameters must be positive.")
    pv_wp = daily_wh / (psh * eff_pv)
    batt_wh = (daily_wh * days) / (dod * eff_inv)
    batt_ah = batt_wh / sys_v
    return {
        "required_pv_Wp": round(pv_wp, 1),
        "battery_energy_Wh": round(batt_wh, 1),
        "battery_capacity_Ah": round(batt_ah, 1),
        "system_voltage_V": sys_v,
    }


def main():
    p = argparse.ArgumentParser(description="Electrical Power Systems Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("current")
    c.add_argument("--phase", type=int, choices=[1, 3], required=True)
    c.add_argument("--kw", type=float, required=True)
    c.add_argument("--voltage", type=float, required=True)
    c.add_argument("--pf", type=float, default=0.85)
    c.add_argument("--eff", type=float, default=1.0)

    v = sub.add_parser("vdrop")
    v.add_argument("--phase", type=int, choices=[1, 3], required=True)
    v.add_argument("--current", type=float, required=True)
    v.add_argument("--length-m", type=float, required=True)
    v.add_argument("--voltage", type=float, required=True)
    v.add_argument("--area-mm2", type=float, required=True)
    v.add_argument("--material", choices=["copper", "aluminum"], default="copper")

    pf = sub.add_parser("pf")
    pf.add_argument("--kw", type=float, required=True)
    pf.add_argument("--pf-old", type=float, required=True)
    pf.add_argument("--pf-new", type=float, required=True)

    s = sub.add_parser("solar")
    s.add_argument("--daily-wh", type=float, required=True)
    s.add_argument("--psh", type=float, required=True)
    s.add_argument("--sys-v", type=float, required=True)
    s.add_argument("--days", type=float, default=1.0)
    s.add_argument("--dod", type=float, default=0.8)

    args = p.parse_args()
    if args.cmd == "current":
        res = calc_current(args.phase, args.kw, args.voltage, args.pf, args.eff)
    elif args.cmd == "vdrop":
        res = calc_vdrop(args.phase, args.current, args.length_m, args.voltage, args.area_mm2, args.material)
    elif args.cmd == "pf":
        res = calc_pf_correction(args.kw, args.pf_old, args.pf_new)
    elif args.cmd == "solar":
        res = calc_solar_battery(args.daily_wh, args.psh, args.sys_v, args.days, args.dod)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
