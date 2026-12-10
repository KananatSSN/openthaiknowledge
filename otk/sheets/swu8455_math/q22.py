"""ข้อ 22 — Andrew pays 95% of 500 = 475 and sells at 112% of that: 532 baht.

The answer is Mario's price. ``check`` steps the two sales."""

from fractions import Fraction

PARAMS = {'cost': 500, 'loss': 5, 'gain': 12}
ANSWER = 532
VARIANTS = [{'gain': 20}, {'loss': 10}, {'cost': 800}]


def solve(cost=500, loss=5, gain=12):
    v = Fraction(cost * (100 - loss) * (100 + gain), 10000)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=500, loss=5, gain=12):
    a = cost - cost * loss / 100
    b = a + a * gain / 100
    return int(round(b)) if abs(b - round(b)) < 1e-9 else b
