"""ข้อ 2.3 — (x + 5)³ − x³ = 15x² + 75x + 125 = 5(3x² + 15x + 25): 5 gallons.

Generalised to side x + d with gallon 3x² + 3dx + d²: (x + d)³ − x³ = d(3x² + 3dx + d²), so the answer is d. ``check`` divides for
several x."""

from fractions import Fraction

PARAMS = {'d': 5}
ANSWER = 5
VARIANTS = [{'d': 2}, {'d': 7}, {'d': 10}]


def solve(d=5):
    return d


def check(d=5):
    vals = {Fraction((x + d) ** 3 - x ** 3, 3 * x * x + 3 * d * x + d * d) for x in range(1, 30)}
    assert len(vals) == 1
    v = vals.pop()
    return int(v) if v.denominator == 1 else float(v)
