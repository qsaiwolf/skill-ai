#!/usr/bin/env python3
"""Deterministic mechanical shaft torsion, fluid pipe/pump, and HVAC calculator."""
import argparse
import json
import math


def calc_shaft(kw: float, rpm: float, dia_mm: float) -> dict:
    if min(kw, rpm, dia_mm) <= 0:
        raise ValueError("Power, RPM, and diameter must be positive.")
    torque_nm = (9550.0 * kw) / rpm
    d_m = dia_mm / 1000.0
    tau_pa = (16.0 * torque_nm) / (math.pi * (d_m ** 3))
    return {
        "torque_Nm": round(torque_nm, 2),
        "max_shear_stress_MPa": round(tau_pa / 1e6, 2),
    }


def calc_pump(flow_m3h: float, head_m: float, eff: float = 0.72, density: float = 1000.0) -> dict:
    if min(flow_m3h, head_m, eff, density) <= 0 or eff > 1.0:
        raise ValueError("Invalid pump parameters.")
    q_m3s = flow_m3h / 3600.0
    p_hyd_w = density * 9.80665 * q_m3s * head_m
    p_shaft_w = p_hyd_w / eff
    return {
        "flow_Ls": round(q_m3s * 1000.0, 2),
        "hydraulic_power_kW": round(p_hyd_w / 1000.0, 3),
        "shaft_power_kW": round(p_shaft_w / 1000.0, 3),
    }


def calc_hvac(airflow_ls: float, delta_t_c: float, max_vel_ms: float = 5.0) -> dict:
    if airflow_ls <= 0 or max_vel_ms <= 0:
        raise ValueError("Airflow and velocity must be positive.")
    q_w = 1.21 * airflow_ls * delta_t_c
    area_m2 = (airflow_ls / 1000.0) / max_vel_ms
    equiv_dia_mm = math.sqrt((4.0 * area_m2) / math.pi) * 1000.0
    return {
        "sensible_capacity_kW": round(q_w / 1000.0, 3),
        "sensible_capacity_BTUh": round((q_w / 1000.0) * 3412.14, 0),
        "min_duct_area_cm2": round(area_m2 * 10000.0, 1),
        "equiv_round_duct_mm": round(equiv_dia_mm, 1),
    }


def main():
    p = argparse.ArgumentParser(description="Mechanical & HVAC Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("shaft")
    s.add_argument("--kw", type=float, required=True)
    s.add_argument("--rpm", type=float, required=True)
    s.add_argument("--dia-mm", type=float, required=True)

    pm = sub.add_parser("pump")
    pm.add_argument("--flow-m3h", type=float, required=True)
    pm.add_argument("--head-m", type=float, required=True)
    pm.add_argument("--eff", type=float, default=0.72)

    hv = sub.add_parser("hvac")
    hv.add_argument("--airflow-ls", type=float, required=True)
    hv.add_argument("--delta-t-c", type=float, required=True)
    hv.add_argument("--max-vel", type=float, default=5.0)

    args = p.parse_args()
    if args.cmd == "shaft":
        res = calc_shaft(args.kw, args.rpm, args.dia_mm)
    elif args.cmd == "pump":
        res = calc_pump(args.flow_m3h, args.head_m, args.eff)
    elif args.cmd == "hvac":
        res = calc_hvac(args.airflow_ls, args.delta_t_c, args.max_vel)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
