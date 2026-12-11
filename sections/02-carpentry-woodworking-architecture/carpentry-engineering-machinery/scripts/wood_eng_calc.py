#!/usr/bin/env python3
"""Deterministic carpentry, wood science, structural beam, cutlist, and CNC calculator."""
import argparse
import json
import math

SPECIES_DB = {
    # species: (modulus_E_MPa, allowable_Fb_MPa, density_kg_m3, c_tangential_per_pct, c_radial_per_pct)
    "white_oak": (12300, 12.0, 755, 0.0036, 0.0019),
    "red_oak": (12500, 11.5, 705, 0.0037, 0.0016),
    "hard_maple": (12600, 13.0, 705, 0.0035, 0.0017),
    "walnut": (11600, 12.0, 610, 0.0027, 0.0019),
    "cherry": (10300, 10.5, 560, 0.0024, 0.0013),
    "ash": (12000, 11.5, 670, 0.0026, 0.0017),
    "douglas_fir": (13400, 10.0, 530, 0.0026, 0.0016),
    "southern_pine": (12300, 9.5, 590, 0.0026, 0.0017),
    "birch_plywood": (8500, 11.0, 680, 0.0002, 0.0002),
    "mdf": (3500, 5.0, 750, 0.0003, 0.0003),
}


def calc_beam(species: str, width_mm: float, depth_mm: float, span_mm: float, load_kg: float, load_type: str = "udl") -> dict:
    if species not in SPECIES_DB:
        raise ValueError(f"Unknown species '{species}'. Choose from: {sorted(SPECIES_DB)}")
    if min(width_mm, depth_mm, span_mm, load_kg) <= 0:
        raise ValueError("Dimensions, span, and load must be positive.")

    E_mpa, Fb_mpa, density, _, _ = SPECIES_DB[species]
    total_N = load_kg * 9.80665
    I_mm4 = (width_mm * (depth_mm ** 3)) / 12.0
    S_mm3 = (width_mm * (depth_mm ** 2)) / 6.0

    if load_type == "udl":
        w_N_per_mm = total_N / span_mm
        M_Nmm = (w_N_per_mm * (span_mm ** 2)) / 8.0
        delta_mm = (5.0 * w_N_per_mm * (span_mm ** 4)) / (384.0 * E_mpa * I_mm4)
    elif load_type == "point":
        M_Nmm = (total_N * span_mm) / 4.0
        delta_mm = (total_N * (span_mm ** 3)) / (48.0 * E_mpa * I_mm4)
    else:
        raise ValueError("load_type must be 'udl' or 'point'")

    stress_mpa = M_Nmm / S_mm3
    l_over_360 = span_mm / 360.0
    return {
        "species": species,
        "I_mm4": round(I_mm4, 2),
        "S_mm3": round(S_mm3, 2),
        "bending_stress_MPa": round(stress_mpa, 3),
        "allowable_Fb_MPa": Fb_mpa,
        "strength_utilization_pct": round((stress_mpa / Fb_mpa) * 100.0, 1),
        "deflection_mm": round(delta_mm, 3),
        "limit_L_over_360_mm": round(l_over_360, 3),
        "passes_L_over_360": delta_mm <= l_over_360,
        "passes_strength": stress_mpa <= Fb_mpa,
        "beam_self_weight_kg": round((width_mm / 1000) * (depth_mm / 1000) * (span_mm / 1000) * density, 2),
    }


def calc_movement(species: str, width_mm: float, delta_mc_pct: float, cut: str = "flat") -> dict:
    if species not in SPECIES_DB:
        raise ValueError(f"Unknown species '{species}'.")
    _, _, _, c_t, c_r = SPECIES_DB[species]
    coeff = c_t if cut == "flat" else (c_r if cut == "quarter" else (c_t + c_r) / 2.0)
    delta_mm = width_mm * coeff * delta_mc_pct
    return {
        "species": species,
        "cut": cut,
        "width_mm": width_mm,
        "delta_mc_pct": delta_mc_pct,
        "coeff_per_pct": round(coeff, 5),
        "expected_movement_mm": round(delta_mm, 3),
    }


def calc_board_feet(thickness_in: float, width_in: float, length_in: float, qty: int = 1, waste_pct: float = 15.0) -> dict:
    bf_each = (thickness_in * width_in * length_in) / 144.0
    net_bf = bf_each * qty
    gross_bf = net_bf * (1.0 + waste_pct / 100.0)
    return {
        "board_feet_each": round(bf_each, 3),
        "net_board_feet": round(net_bf, 3),
        "gross_board_feet_with_waste": round(gross_bf, 3),
        "waste_pct": waste_pct,
    }


def nest_1d_cutlist(stock_length_mm: float, parts_mm: list, kerf_mm: float = 3.2) -> dict:
    sorted_parts = sorted([float(x) for x in parts_mm], reverse=True)
    for p in sorted_parts:
        if p > stock_length_mm:
            raise ValueError(f"Part {p} mm exceeds stock length {stock_length_mm} mm.")
    boards = []
    for p in sorted_parts:
        placed = False
        for b in boards:
            needed = p + (kerf_mm if b["parts"] else 0.0)
            if b["remaining"] >= needed:
                b["parts"].append(p)
                b["remaining"] = round(b["remaining"] - needed, 3)
                placed = True
                break
        if not placed:
            boards.append({"parts": [p], "remaining": round(stock_length_mm - p, 3)})
    total_used = sum(sorted_parts)
    total_stock = len(boards) * stock_length_mm
    return {
        "stock_length_mm": stock_length_mm,
        "kerf_mm": kerf_mm,
        "boards_required": len(boards),
        "yield_pct": round((total_used / total_stock) * 100.0, 2) if total_stock else 0.0,
        "boards": boards,
    }


def calc_cnc(rpm: int, flutes: int, feed_mm_min: float, tool_dia_mm: float) -> dict:
    if rpm <= 0 or flutes <= 0 or tool_dia_mm <= 0:
        raise ValueError("RPM, flutes, and tool diameter must be positive.")
    chipload_mm = feed_mm_min / (rpm * flutes)
    rim_speed_m_min = (math.pi * tool_dia_mm * rpm) / 1000.0
    return {
        "rpm": rpm,
        "flutes": flutes,
        "feed_mm_min": feed_mm_min,
        "tool_dia_mm": tool_dia_mm,
        "chipload_mm_per_tooth": round(chipload_mm, 4),
        "rim_speed_m_min": round(rim_speed_m_min, 2),
    }


def main():
    parser = argparse.ArgumentParser(description="Carpentry & Engineering Calculator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("beam")
    b.add_argument("--species", required=True)
    b.add_argument("--width-mm", type=float, required=True)
    b.add_argument("--depth-mm", type=float, required=True)
    b.add_argument("--span-mm", type=float, required=True)
    b.add_argument("--load-kg", type=float, required=True)
    b.add_argument("--load-type", choices=["udl", "point"], default="udl")

    m = sub.add_parser("movement")
    m.add_argument("--species", required=True)
    m.add_argument("--width-mm", type=float, required=True)
    m.add_argument("--delta-mc", type=float, required=True)
    m.add_argument("--cut", choices=["flat", "quarter", "rift"], default="flat")

    bf = sub.add_parser("boardfeet")
    bf.add_argument("--thickness-in", type=float, required=True)
    bf.add_argument("--width-in", type=float, required=True)
    bf.add_argument("--length-in", type=float, required=True)
    bf.add_argument("--qty", type=int, default=1)
    bf.add_argument("--waste-pct", type=float, default=15.0)

    c = sub.add_parser("cutlist")
    c.add_argument("--stock-mm", type=float, required=True)
    c.add_argument("--kerf-mm", type=float, default=3.2)
    c.add_argument("--parts", nargs="+", type=float, required=True)

    cnc = sub.add_parser("cnc")
    cnc.add_argument("--rpm", type=int, required=True)
    cnc.add_argument("--flutes", type=int, required=True)
    cnc.add_argument("--feed-mm-min", type=float, required=True)
    cnc.add_argument("--dia-mm", type=float, required=True)

    args = parser.parse_args()
    if args.cmd == "beam":
        res = calc_beam(args.species, args.width_mm, args.depth_mm, args.span_mm, args.load_kg, args.load_type)
    elif args.cmd == "movement":
        res = calc_movement(args.species, args.width_mm, args.delta_mc, args.cut)
    elif args.cmd == "boardfeet":
        res = calc_board_feet(args.thickness_in, args.width_in, args.length_in, args.qty, args.waste_pct)
    elif args.cmd == "cutlist":
        res = nest_1d_cutlist(args.stock_mm, args.parts, args.kerf_mm)
    elif args.cmd == "cnc":
        res = calc_cnc(args.rpm, args.flutes, args.feed_mm_min, args.dia_mm)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
