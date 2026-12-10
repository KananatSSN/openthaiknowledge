"""ข้อ 16 — simple interest 50000·2%·146/365 = 400, so 50400 comes back (option 2).

The answer is the amount returned for principal P, rate r% a year and d days. ``check`` adds the interest day by day."""

from fractions import Fraction

PARAMS = {'P': 50000, 'r': 2, 'd': 146}
ANSWER = 50400
VARIANTS = [{'d': 73}, {'r': 3}, {'P': 36500, 'r': 4, 'd': 100}]
TOL = 1e-9


def solve(P=50000, r=2, d=146):
    v = P + Fraction(P * r * d, 100 * 365)
    return int(v) if v.denominator == 1 else float(v)


def check(P=50000, r=2, d=146):
    daily = P * r / 100 / 365
    return P + sum(daily for _ in range(d))
