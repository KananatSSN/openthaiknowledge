"""ข้อ 13 — 120% of the cost is 235, so the cost is (100/120) × 235 = 1175/6 ≈ 195.83 baht (option 3).

The answer is the cost. The item asks for the way to compute it; the answer records its value. ``check`` divides by 1.2."""

from fractions import Fraction

PARAMS = {'sale': 235, 'gain': 20}
ANSWER = 195.83333333333334
VARIANTS = [{'sale': 300}, {'gain': 25}, {'sale': 540, 'gain': 35}]
TOL = 1e-9
NOTE = 'No rounding is asked for; the exact cost is 1175/6 baht.'


def solve(sale=235, gain=20):
    v = Fraction(100 * sale, 100 + gain)
    return int(v) if v.denominator == 1 else float(v)


def check(sale=235, gain=20):
    return sale / (1 + gain / 100)
