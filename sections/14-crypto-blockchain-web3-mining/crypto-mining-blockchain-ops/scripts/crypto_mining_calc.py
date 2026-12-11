#!/usr/bin/env python3
"""Deterministic PoW mining profitability, thermal/circuit load, APY, and AMM impermanent loss calculator."""
import argparse
import json
import math


def calc_mining(hashrate_ths: float, watts: float, kwh_cost: float, difficulty: float, reward: float, coin_price: float, pool_fee_pct: float = 1.0) -> dict:
    if min(hashrate_ths, watts, difficulty, reward, coin_price) <= 0 or kwh_cost < 0:
        raise ValueError("Invalid mining parameters.")
    h_hs = hashrate_ths * 1e12
    coins_per_day = (h_hs * 86400.0 / (difficulty * (2 ** 32))) * reward
    net_coins = coins_per_day * (1.0 - pool_fee_pct / 100.0)
    gross_rev = net_coins * coin_price
    kwh_per_day = (watts / 1000.0) * 24.0
    elec_cost = kwh_per_day * kwh_cost
    net_profit = gross_rev - elec_cost
    return {
        "efficiency_J_per_TH": round(watts / hashrate_ths, 2),
        "expected_coins_per_day": round(net_coins, 8),
        "gross_revenue_usd_day": round(gross_rev, 2),
        "electricity_cost_usd_day": round(elec_cost, 2),
        "net_profit_usd_day": round(net_profit, 2),
        "breakeven_kwh_usd": round(gross_rev / kwh_per_day, 4) if kwh_per_day else 0.0,
    }


def calc_thermal_load(total_watts: float, voltage: float = 240.0) -> dict:
    if total_watts <= 0 or voltage <= 0:
        raise ValueError("Watts and voltage must be positive.")
    btu_hr = total_watts * 3.41214
    tons_ac = btu_hr / 12000.0
    amps = total_watts / voltage
    return {
        "total_watts": total_watts,
        "heat_BTU_per_hr": round(btu_hr, 1),
        "cooling_tons_AC": round(tons_ac, 2),
        "continuous_amps": round(amps, 2),
        "min_breaker_125pct_amps": round(amps * 1.25, 2),
    }


def calc_il(price_ratio: float) -> dict:
    if price_ratio <= 0:
        raise ValueError("Price ratio must be positive.")
    il = (2.0 * math.sqrt(price_ratio) / (1.0 + price_ratio)) - 1.0
    return {
        "price_ratio": price_ratio,
        "impermanent_loss_pct": round(il * 100.0, 3),
    }


def main():
    p = argparse.ArgumentParser(description="Crypto Mining & DeFi Calculator")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("mining")
    m.add_argument("--hashrate-ths", type=float, required=True)
    m.add_argument("--watts", type=float, required=True)
    m.add_argument("--kwh-cost", type=float, required=True)
    m.add_argument("--difficulty", type=float, required=True)
    m.add_argument("--reward", type=float, default=3.125)
    m.add_argument("--btc-price", type=float, required=True)
    m.add_argument("--pool-fee-pct", type=float, default=1.0)

    th = sub.add_parser("thermal")
    th.add_argument("--total-watts", type=float, required=True)
    th.add_argument("--voltage", type=float, default=240.0)

    il = sub.add_parser("il")
    il.add_argument("--price-ratio", type=float, required=True)

    args = p.parse_args()
    if args.cmd == "mining":
        res = calc_mining(args.hashrate_ths, args.watts, args.kwh_cost, args.difficulty, args.reward, args.btc_price, args.pool_fee_pct)
    elif args.cmd == "thermal":
        res = calc_thermal_load(args.total_watts, args.voltage)
    elif args.cmd == "il":
        res = calc_il(args.price_ratio)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
