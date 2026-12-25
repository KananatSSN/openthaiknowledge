"""ข้อ 6 — under the root is −(4ˣ − 2ʸ)², so y = 2x and log₃ 3x = 2: x = 3, y = 6 and x² + y = 15.

2 is ``k``. ``check`` tests the sign under the root and finds x by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 15
VARIANTS = [{'k': 1}, {'k': 0}, {'k': Fraction(3, 2)}]


def solve(k):
    x = 3 ** (k - 1)
    return x * x + 2 * x


def check(k):
    under = lambda x, y: 2 ** (2 * x + y + 1) - 16 ** x - 4 ** y
    for i in range(-6, 7):
        x = i / 2
        assert under(x, 2 * x) == 0 and all(under(x, 2 * x + j / 4) < 0 for j in range(-8, 9) if j)
    lo, hi = 1e-9, 1e6
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.log(3 * x, 3) < k else (lo, x)
    return lo * lo + 2 * lo
