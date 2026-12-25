"""ข้อ 21 — t − 1/t = 8/3 with t > 0 gives t = 3, x = y³; y³ − 12y is least at y = 2: −16.

``v`` is the 8/3 and ``m`` the 12. ``check`` finds t by bisection and narrows y."""
import math
from fractions import Fraction

PARAMS = {'v': Fraction(8, 3), 'm': 12}
ANSWER = -16
VARIANTS = [{'m': 27}, {'v': Fraction(3, 2)}, {'v': Fraction(15, 4), 'm': 32}]


def solve(v, m):
    t = (v + math.sqrt(v * v + 4)) / 2
    y = (m / t) ** (1 / (t - 1))
    return y ** t - m * y


def check(v, m):
    x_of = {}

    def value(y):
        lo, hi = 1.0 + 1e-9, 40.0                         # the power t with x = yᵗ
        for _ in range(60):
            t = (lo + hi) / 2
            x = y ** t
            lo, hi = (t, hi) if math.log(x) / math.log(y) - math.log(y) / math.log(x) < v else (lo, t)
        x_of[y] = y ** lo
        return x_of[y] - m * y
    lo, hi = 1.001, 20.0
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if value(a) > value(b) else (lo, b)
    return value(lo)
