"""ข้อ 21 — passing head-on at 25 m/s for 15 s covers 375 m = 5x; same way at 5 m/s takes 75 s.

The answer is the seconds. ``check`` steps second by second."""

from fractions import Fraction

PARAMS = {'v1': 36, 'v2': 54, 't': 15}
ANSWER = 75
VARIANTS = [{'t': 12}, {'v1': 18}, {'v2': 72}]


def solve(v1=36, v2=54, t=15):
    total = Fraction((v1 + v2) * 1000, 3600) * t
    v = total / Fraction(abs(v2 - v1) * 1000, 3600)
    return int(v) if v.denominator == 1 else float(v)


def check(v1=36, v2=54, t=15):
    total = (v1 + v2) / 3.6 * t
    d, s = 0.0, 0
    while d < total - 1e-9:
        d += abs(v2 - v1) / 3.6
        s += 1
    v = s if abs(d - total) < 1e-9 else total / (abs(v2 - v1) / 3.6)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
