"""ข้อ 10 — together 2448/12 = 204 km/h = v + 3v, so v = 51 and B is 102 km/h faster.

The answer is the difference. ``check`` tries every speed."""

from fractions import Fraction

PARAMS = {'dist': 2448, 'hours': 12, 'k': 3}
ANSWER = 102
VARIANTS = [{'k': 2}, {'hours': 8}, {'dist': 1200}]


def solve(dist=2448, hours=12, k=3):
    v = Fraction(dist, hours * (1 + k))
    d = (k - 1) * v
    return int(d) if d.denominator == 1 else float(d)


def check(dist=2448, hours=12, k=3):
    for v4 in range(1, 100000):
        v = Fraction(v4, 4)
        if (v + k * v) * hours == dist:
            d = (k - 1) * v
            return int(d) if d.denominator == 1 else float(d)
    return None
