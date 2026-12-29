"""ข้อ 15 — x = 2 makes the bottom 0, so the domain is not all of x ≥ 4/3; between 4/3 and 2 the bottom is negative, so y < 0 occurs.

``check`` evaluates y over the domain."""
from fractions import Fraction as F
from math import sqrt

PARAMS = {'hole': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'hole': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(hole=False):
    return _label(hole, False)          # hole: ก says {x | x ≥ 4/3 and x ≠ 2}


def check(hole=False):
    xs = [F(i, 12) for i in range(-60, 121)]
    D = [x for x in xs if 3 * x - 4 >= 0 and x * x - 3 * x + 2 != 0]
    ys = [(sqrt(3 * x - 4) + 12) / float(x * x - 3 * x + 2) for x in D]
    return _label(D == [x for x in xs if x >= F(4, 3) and not (hole and x == 2)], min(ys) >= 0)
