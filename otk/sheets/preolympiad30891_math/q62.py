"""ข้อ 62 — 25 + 24k > 0 needs k > −25/24, so the least integer is −1.

6x² − bx − k = 0. ``check`` counts sign changes of the quadratic about its vertex."""
from fractions import Fraction

PARAMS = {'b': 5}
ANSWER = -1
VARIANTS = [{'b': 10}, {'b': 12}, {'b': 1}]


def solve(b=5):
    return -(b * b) // 24 + 1                    # least integer greater than −b²/24


def check(b=5):
    vertex = Fraction(b, 12)
    return next(k for k in range(-200, 200) if 6 * vertex ** 2 - b * vertex - k < 0)
