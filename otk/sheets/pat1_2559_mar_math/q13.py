"""ข้อ 13 — P meets the x axis at 1 and −5 and has vertex (−2, 3). E has centre (−2, 0), a = 3, and 2√(9 + c²) = 2√13 gives
c = 2, b² = 5: (x + 2)²/9 + y²/5 = 1, that is 5x² + 20x + 9y² = 25.

P is x² + px + qy = r and ``sum2`` the square of the given sum. The answer is (centre x, a², b²). ``check`` finds the
intercepts and c numerically."""
import math
from fractions import Fraction

PARAMS = {'p': 4, 'q': 3, 'r': 5, 'sum2': 52}
ANSWER = (-2, 9, 5)
TOL = 1e-7
VARIANTS = [{'q': 9, 'sum2': 12}, {'q': 4, 'r': 12, 'sum2': 80}, {'p': -6, 'q': 5, 'r': 16, 'sum2': 136}]


def solve(p, q, r, sum2):
    a2 = r + Fraction(p * p, 4)
    c2 = Fraction(sum2, 4) - (a2 / q) ** 2
    return -Fraction(p, 2), a2, a2 - c2


def check(p, q, r, sum2):
    y = lambda x: (r - x * x - p * x) / q
    top = -p / 2
    lo, hi = top, top + 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if y(x) > 0 else (lo, x)
    a = lo - top
    u, v = 0.0, 100.0
    for _ in range(100):
        c = (u + v) / 2
        far = math.dist((top, y(top)), (top - c, 0)) + math.dist((top, y(top)), (top + c, 0))
        u, v = (c, v) if far ** 2 < sum2 else (u, c)
    assert u < a
    return top, a * a, a * a - u * u
