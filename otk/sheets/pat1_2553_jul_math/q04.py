"""ข้อ 4 — for 0 ≤ x < 1 it is (−1 − x)/(2x − 3) > 1; the bottom is negative, so 1 + x > 3 − 2x and x > ⅔: (⅔, 1).

The 3 is ``c``. The answer is the two ends. ``check`` scans the printed inequality."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (Fraction(2, 3), 1)
VARIANTS = [{'c': 2}, {'c': Fraction(5, 2)}, {'c': Fraction(7, 2)}]


def solve(c):
    return Fraction(c - 1) / 3, 1


def check(c):
    n = 1200
    inside = [x for x in (Fraction(k, n) for k in range(n)) if (abs(1 - x) - 2) / (x + abs(x) - c) > 1]
    step = Fraction(1, n)
    assert len(inside) == (inside[-1] - inside[0]) / step + 1
    return inside[0] - step, inside[-1] + step
