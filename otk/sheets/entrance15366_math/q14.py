"""ข้อ 14 — the range of r⁻¹ is the domain of r: y² = x²(1 − 2x)/(3x + 1) ≥ 0 gives −1/3 < x ≤ 1/2.

``check`` tests fine steps of x against the options."""
from fractions import Fraction as F

PARAMS = {'a': 2, 'b': 3}
ANSWER = '1'
VARIANTS = [{'a': -2, 'b': -3}, {'a': 0, 'b': 0}]
_O = (lambda x: F(-1, 3) < x <= F(1, 2), lambda x: F(-1, 2) <= x < F(1, 3), lambda x: x != F(-1, 3), lambda x: True)


def solve(a=2, b=3):
    # ax³ + bxy² − x² + y² = 0 → y²(bx + 1) = x²(1 − ax)
    if (a, b) == (0, 0):
        return '4'
    low, high = F(-1, b), F(1, a)
    if b > 0:
        return '1' if (low, high) == (F(-1, 3), F(1, 2)) else 'ไม่มี'
    return '2' if (high, low) == (F(-1, 2), F(1, 3)) else 'ไม่มี'


def check(a=2, b=3):
    xs = [F(k, 12) for k in range(-60, 61)]
    has = [x for x in xs if (x * x * (1 - a * x) >= 0 and b * x + 1 > 0) or (x * x * (1 - a * x) <= 0 and b * x + 1 < 0)
           or (b * x + 1 == 0 and x * x * (1 - a * x) == 0)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if [x for x in xs if o(x)] == has) or 'ไม่มี'
