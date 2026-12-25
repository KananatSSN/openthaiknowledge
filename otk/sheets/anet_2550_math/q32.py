"""ข้อ 32 — 3g(x) + 5 = 3x² + 3x − 1, so g(x) = x² + x − 2 and g(5) = 28.

5 is ``x``. ``check`` finds g(x) by bisection on f."""
from fractions import Fraction

PARAMS = {'x': 5}
ANSWER = 28
VARIANTS = [{'x': 0}, {'x': -4}, {'x': Fraction(1, 2)}]


def solve(x):
    return x * x + x - 2


def check(x):
    want = float(3 * x * x + 3 * x - 1)
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        g = (lo + hi) / 2
        lo, hi = (g, hi) if 3 * g + 5 < want else (lo, g)
    return lo
