"""ข้อ 14 — 21 of 31 days is (21/31) × 100 = 2100/31 ≈ 67.74% (option 2).

The answer is the percentage. The item asks for the way to compute it; the answer records its value. ``check`` divides in floats."""

from fractions import Fraction

PARAMS = {'days': 21, 'month': 31}
ANSWER = 67.74193548387096
VARIANTS = [{'days': 25}, {'month': 30}, {'days': 18, 'month': 28}]
TOL = 1e-9


def solve(days=21, month=31):
    v = Fraction(100 * days, month)
    return int(v) if v.denominator == 1 else float(v)


def check(days=21, month=31):
    return days / month * 100
