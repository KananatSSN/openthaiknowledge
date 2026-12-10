"""ข้อ 16 — 85% of the cost is 8700, so the cost is (100/85) × 8700 = 174000/17 ≈ 10235.29 baht (option 4).

The answer is the cost. The item asks for the way to compute it; the answer records its value. ``check`` divides by 0.85."""

from fractions import Fraction

PARAMS = {'sale': 8700, 'loss': 15}
ANSWER = 10235.29411764706
VARIANTS = [{'loss': 25}, {'sale': 6800}, {'sale': 4500, 'loss': 10}]
TOL = 1e-9
NOTE = 'No rounding is asked for; the exact cost is 174000/17 baht.'


def solve(sale=8700, loss=15):
    v = Fraction(100 * sale, 100 - loss)
    return int(v) if v.denominator == 1 else float(v)


def check(sale=8700, loss=15):
    return sale / (1 - loss / 100)
