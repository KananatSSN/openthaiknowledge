"""ข้อ 23 — the area is least where the parabola runs parallel to the line: 2x = 7/2, (7/4, 49/16).

``m`` is the slope 7/2. ``check`` finds the nearest point by narrowing."""
import math
from fractions import Fraction

PARAMS = {'m': Fraction(7, 2)}
ANSWER = (Fraction(7, 4), Fraction(49, 16))
TOL = 1e-5
VARIANTS = [{'m': 0}, {'m': -3}, {'m': 5}]


def solve(m):
    x = Fraction(m) / 2
    return x, x * x


def check(m):
    m = float(m)
    far = lambda x: (x * x - m * x + m * m + 1) / math.hypot(m, 1)    # from the line y = mx − m² − 1
    lo, hi = -10.0, 10.0
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if far(a) > far(b) else (lo, b)
    return lo, lo * lo
