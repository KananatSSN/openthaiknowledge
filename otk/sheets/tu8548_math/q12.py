"""ข้อ 12 — overtaking at 18 km/h = 5 m/s relative for 60 s covers both trains, 300 m = 5L: L = 60 m.

The answer is the second train's length. ``check`` steps second by second."""

from fractions import Fraction

PARAMS = {'v1': 18, 'v2': 36, 't': 60, 'ratio': 4}
ANSWER = 60
VARIANTS = [{'t': 72}, {'ratio': 5}, {'v1': 54, 'v2': 72}]
TOL = 1e-6


def solve(v1=18, v2=36, t=60, ratio=4):
    rel = Fraction(abs(v2 - v1) * 1000, 3600)
    v = rel * t / (ratio + 1)
    return int(v) if v.denominator == 1 else float(v)


def check(v1=18, v2=36, t=60, ratio=4):
    rel = abs(v2 - v1) / 3.6
    d = 0.0
    for _ in range(t):
        d += rel
    v = d / (ratio + 1)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
