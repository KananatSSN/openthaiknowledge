"""ข้อ 11 — (x − 3)²/4 − (y − 3)²/16 = 1 has the vertices (1, 3) and (5, 3): 4c = 4, and the parabola above the axis is (x − 3)² = 4(y − 2).

``F`` is the constant 11. The answer is the vertex and 4c. ``check`` finds the vertices from the equation and uses the distances to focus and
directrix."""
import math
from fractions import Fraction

PARAMS = {'F': 11}
ANSWER = (3, 2, 4)
VARIANTS = [{'F': 23}, {'F': -9}, {'F': 2}]


def solve(F):
    a = math.sqrt(Fraction(27 - F, 4))
    return 3, 3 - a / 2, 2 * a


def check(F):
    # on the axis y = 3: 4x² − 24x + 9 + F = 0
    d = math.sqrt(24 ** 2 - 16 * (9 + F))
    p, q = (24 - d) / 8, (24 + d) / 8
    focus = (p + q) / 2
    line = 3 - (q - focus)                                # the directrix is as far from an end as the focus
    return focus, (3 + line) / 2, 4 * (3 - (3 + line) / 2)
