"""ข้อ 4 — cos(π/2 + u) = −sin u, and sin(A − B) with cos A = 4/5, tan B = 4/3 is 9/25 − 16/25.

``check`` evaluates the inverse functions."""
from fractions import Fraction as F
from math import acos, atan, cos, pi

PARAMS = {'a': (3, 4, 5), 'b': (4, 3, 5)}       # (opposite, adjacent, hypotenuse) of each angle
ANSWER = 1.28
VARIANTS = [{'b': (5, 12, 13)}, {'a': (8, 15, 17)}]


def solve(a=(3, 4, 5), b=(4, 3, 5)):
    return 1 - F(a[0] * b[1] - a[1] * b[0], a[2] * b[2])


def check(a=(3, 4, 5), b=(4, 3, 5)):
    return 1 + cos(pi / 2 + (acos(a[1] / a[2]) - atan(b[0] / b[1])))
