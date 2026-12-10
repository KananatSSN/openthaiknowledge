"""ข้อ 10 — the exterior angle 180 − x leaves x inside; with the apex 30° and the bisected angle 2x: x + 30 + 2x = 180, x = 50°.

The answer is x. ``check`` tries whole angles."""

from fractions import Fraction

PARAMS = {'apex': 30}
ANSWER = 50
VARIANTS = [{'apex': 45}, {'apex': 60}, {'apex': 15}]


def solve(apex=30):
    v = Fraction(180 - apex, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(apex=30):
    return next((x for x in range(1, 180) if x + apex + 2 * x == 180), None)
