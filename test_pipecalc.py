"""Tests for pipecalc. Run:  python -m pytest   or   python test_pipecalc.py"""
import math
import pipecalc as pc


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def test_weight_per_metre_matches_geometry():
    # 60.3 x 3.91 stainless: pi * (60.3 - 3.91) * 3.91 * 7.93 / 1000
    expected = math.pi * (60.3 - 3.91) * 3.91 * 7.93 / 1000
    assert close(pc.weight_per_metre(60.3, 3.91), expected)
    assert round(pc.weight_per_metre(60.3, 3.91), 3) == 5.493


def test_total_weight():
    one = pc.weight_per_metre(21.34, 2.11)
    assert close(pc.total_weight(21.34, 2.11, 6.1, 100), one * 6.1 * 100)


def test_carbon_steel_lighter_than_stainless():
    assert pc.weight_per_metre(114.3, 6.02, pc.DENSITY["carbon"]) < pc.weight_per_metre(114.3, 6.02)


def test_barlow():
    p = pc.barlow_pressure(60.3, 3.91, 100)          # 2 * 100 * 3.91 / 60.3
    assert close(p["MPa"], 2 * 100 * 3.91 / 60.3)
    assert close(p["bar"], p["MPa"] * 10)
    assert close(p["psi"], p["MPa"] * 145.0377)


def test_bad_input_rejected():
    for args in [(0, 2), (10, 0), (10, 5)]:
        try:
            pc.weight_per_metre(*args)
        except ValueError:
            continue
        raise AssertionError(f"no error for {args}")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)


def test_invalid_quantity():
    for value in (0,-1,1.5,True,float("nan")):
        try:
            pc.total_weight(60.3,3.91,6,value)
        except ValueError:
            continue
        raise AssertionError(value)
