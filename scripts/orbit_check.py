#!/usr/bin/env python3
"""Kepler's-third-law sanity check for space documentary numbers.

Examples:
  orbit_check.py --a-km 384400 --mass earth            # period of a moon at that distance
  orbit_check.py --period-days 3.55 --mass jupiter     # semi-major axis for that period
  orbit_check.py --a-au 1 --mass sun --shown-days 365  # compare against a value you plan to show
"""
import argparse, math, sys

G = 6.67430e-11
MASS = {"sun": 1.98847e30, "earth": 5.9722e24, "moon": 7.346e22, "mars": 6.4171e23,
        "jupiter": 1.89813e27, "saturn": 5.6834e26, "uranus": 8.6813e25, "neptune": 1.02409e26}
AU = 1.495978707e11

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mass", required=True, help="central body name (%s) or kg value" % ", ".join(MASS))
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--a-km", type=float, help="semi-major axis in km")
    g.add_argument("--a-au", type=float, help="semi-major axis in AU")
    g.add_argument("--period-days", type=float, help="orbital period in days")
    p.add_argument("--shown-days", type=float, help="period you intend to show; reports the error")
    p.add_argument("--shown-km", type=float, help="distance you intend to show; reports the error")
    a = p.parse_args()
    try:
        M = MASS[a.mass.lower()] if a.mass.lower() in MASS else float(a.mass)
    except ValueError:
        sys.exit(f"unknown mass '{a.mass}'")
    mu = G * M
    if a.period_days is not None:
        T = a.period_days * 86400
        sma = (mu * T * T / (4 * math.pi ** 2)) ** (1 / 3)
    else:
        sma = a.a_km * 1e3 if a.a_km is not None else a.a_au * AU
        T = 2 * math.pi * math.sqrt(sma ** 3 / mu)
    days = T / 86400
    print(f"semi-major axis: {sma/1e3:,.0f} km ({sma/AU:.4f} AU)")
    print(f"period:          {days:,.3f} days ({days/365.25:.4f} years)")
    status = 0
    for shown, true, unit in ((a.shown_days, days, "days"), (a.shown_km, sma / 1e3, "km")):
        if shown is not None:
            err = abs(shown - true) / true * 100
            ok = err <= 2
            print(f"shown {shown:,.3f} {unit}: error {err:.2f}% -> {'OK' if ok else 'CHECK SOURCE'}")
            status |= (not ok)
    sys.exit(status)

if __name__ == "__main__":
    main()
