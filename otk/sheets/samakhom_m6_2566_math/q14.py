"""ข้อ 14 — H has the vertex (0, 1) and P is x² = −4(y − 1); they meet at (0, 1) and (±4, −3), on the circle with centre (0, −3): 4.

H is y²/a² − x²/``b2`` = 1 with ``a`` = 1 and b² = 2. ``check`` finds the meeting point by bisection and then the circle."""
import math
from fractions import Fraction

PARAMS = {'a': 1, 'b2': 2}
ANSWER = 4
VARIANTS = [{'b2': 1}, {'a': 2, 'b2': 8}, {'a': 1, 'b2': 5}]


def solve(a, b2):
    y = -a - Fraction(4 * a ** 3, b2)
    return (5 * a - y) / 2


def check(a, b2):
    curve = lambda x: a - x * x / (4 * a)                 # focus (0, 0), vertex (0, a)
    assert abs(math.hypot(3, curve(3)) - (2 * a - curve(3))) < 1e-9
    g = lambda x: curve(x) ** 2 / a ** 2 - x * x / b2 - 1
    lo, hi = 2 * a, 1000.0                                # on the X axis P is inside; far out it is beyond H
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    y = curve(lo)
    k = (a * a - lo * lo - y * y) / (2 * (a - y))         # the centre (0, k) is as far from (0, a) as from (x, y)
    return a - k
