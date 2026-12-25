"""ข้อ 31 — the two roots u, v have u − v = 1 and u² − v² = 5 − 2x, so u = 3 − x and 2x² − 9x − 5 = 0. x = 5 makes u negative; x = −½
fits. The expression is |3 − 2x| = 4.

The constants under the roots are ``c`` and c − 5. ``check`` scans the equation and evaluates the printed expression."""
import math
from fractions import Fraction

PARAMS = {'c': 14}
ANSWER = 4
TOL = 1e-7
VARIANTS = [{'c': 20}, {'c': 27}, {'c': 35}]


def solve(c):
    x = Fraction(9 - math.isqrt(81 - 8 * (9 - c)), 4)
    assert (3 - x) ** 2 == c + 3 * x - x * x and x <= 2
    return abs(3 - 2 * x)


def check(c):
    def g(x):
        u, v = c + 3 * x - x * x, c - 5 + 5 * x - x * x
        return math.sqrt(u) - math.sqrt(v) - 1 if min(u, v) >= 0 else None
    xs = [-10.0037 + k / 100 for k in range(2500)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) is not None and g(b) is not None and g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    x = max(roots)
    return abs((4 - 12 / x + 9 / x ** 2) / (3 / x ** 2 - 2 / x))
