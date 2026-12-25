"""ข้อ 7 — z = 2(cos 120° + i sin 120°); three cosines in a row add to 0, and the last two give −1: 4048 − 1 = 4047.

``m`` and ``n`` are the 2024 and 2567. ``check`` finds the angle by bisection and adds the cosines."""
import math
from fractions import Fraction

PARAMS = {'m': 2024, 'n': 2567}
ANSWER = 4047
VARIANTS = [{'n': 2566}, {'n': 30}, {'m': 5, 'n': 100}]


def solve(m, n):
    return 2 * m + (0, Fraction(-1, 2), -1)[n % 3]


def check(m, n):
    a, b = 1.8, 2.4                                       # sin 3θ goes up through 0 here, with cos 3θ > 0
    for _ in range(100):
        t = (a + b) / 2
        a, b = (t, b) if math.sin(3 * t) < 0 else (a, t)
    assert math.cos(3 * a) > 0
    return m * 8 ** (1 / 3) + sum(math.cos(k * a) for k in range(1, n + 1))
