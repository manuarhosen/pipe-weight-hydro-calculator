"""
pipecalc - pipe weight and hydrostatic test pressure calculator.

Plain geometry and Barlow's formula only. No values copied from any standard:
the allowable stress for the hydro test must come from YOUR product standard
or specification.

    python pipecalc.py weight --od 60.3 --wall 3.91 --length 6 --qty 50
    python pipecalc.py hydro  --od 60.3 --wall 3.91 --stress 85

Author: Manuar Hosen Khan - https://manuarhosen.com - MIT licence
"""
import argparse
import math

# Typical densities in g/cm3 (general engineering values, not from a standard).
DENSITY = {
    "stainless": 7.93,   # austenitic stainless steel (e.g. 304/316 family)
    "duplex": 7.80,      # duplex stainless steel
    "carbon": 7.85,      # carbon steel
    "316": 8.0, "aluminium": 2.70, "copper": 8.96, "titanium": 4.51,
}

PSI_PER_MPA = 145.0377
BAR_PER_MPA = 10.0


def weight_per_metre(od_mm, wall_mm, density=DENSITY["stainless"]):
    """Mass of 1 m of pipe in kg.

    Cross-section area of a tube = pi * (OD - t) * t   (mm2)
    kg/m = area (mm2) * density (g/cm3) / 1000
    """
    if not all(math.isfinite(v) and v > 0 for v in (od_mm, wall_mm, density)):
        raise ValueError("OD and wall must be positive")
    if wall_mm * 2 >= od_mm:
        raise ValueError("wall is too thick for this OD")
    area_mm2 = math.pi * (od_mm - wall_mm) * wall_mm
    return area_mm2 * density / 1000.0


def total_weight(od_mm, wall_mm, length_m, qty=1, density=DENSITY["stainless"]):
    """Total mass in kg for qty pieces of length_m metres."""
    if not math.isfinite(length_m) or length_m <= 0 or type(qty) is not int or qty <= 0:
        raise ValueError("length and quantity must be positive")
    return weight_per_metre(od_mm, wall_mm, density) * length_m * qty


def barlow_pressure(od_mm, wall_mm, stress_mpa):
    """Barlow's formula P = 2 * S * t / D.

    stress_mpa = allowed fibre stress S in MPa. Take it from your product
    standard or specification (often a % of the specified minimum yield).
    Returns a dict with MPa, bar and psi.
    """
    if wall_mm*2 >= od_mm or not all(math.isfinite(v) and v > 0 for v in (od_mm,wall_mm,stress_mpa)):
        raise ValueError("OD, wall and stress must be positive")
    p_mpa = 2.0 * stress_mpa * wall_mm / od_mm
    return {"MPa": p_mpa, "bar": p_mpa * BAR_PER_MPA, "psi": p_mpa * PSI_PER_MPA}


def _main():
    ap = argparse.ArgumentParser(description="Pipe weight and hydro test pressure calculator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    w = sub.add_parser("weight", help="weight per metre and total weight")
    w.add_argument("--od", type=float, required=True, help="outside diameter, mm")
    w.add_argument("--wall", type=float, required=True, help="wall thickness, mm")
    w.add_argument("--length", type=float, default=1.0, help="length of one piece, m")
    w.add_argument("--qty", type=int, default=1, help="number of pieces")
    w.add_argument("--material", choices=sorted(DENSITY), default="stainless")

    h = sub.add_parser("hydro", help="test pressure by Barlow's formula")
    h.add_argument("--od", type=float, required=True, help="outside diameter, mm")
    h.add_argument("--wall", type=float, required=True, help="wall thickness, mm")
    h.add_argument("--stress", type=float, required=True,
                   help="allowed stress S in MPa (from your standard / specification)")

    a = ap.parse_args()
    if a.cmd == "weight":
        d = DENSITY[a.material]
        kgm = weight_per_metre(a.od, a.wall, d)
        tot = total_weight(a.od, a.wall, a.length, a.qty, d)
        print(f"{a.od} x {a.wall} mm, {a.material} ({d} g/cm3)")
        print(f"  weight per metre : {kgm:.3f} kg/m")
        print(f"  {a.qty} x {a.length} m     : {tot:,.2f} kg")
    else:
        p = barlow_pressure(a.od, a.wall, a.stress)
        print(f"{a.od} x {a.wall} mm at S = {a.stress} MPa")
        print(f"  test pressure    : {p['MPa']:.2f} MPa = {p['bar']:.1f} bar = {p['psi']:,.0f} psi")
        print("  Always check the pressure, rounding and maximum required by your product standard.")


if __name__ == "__main__":
    _main()
