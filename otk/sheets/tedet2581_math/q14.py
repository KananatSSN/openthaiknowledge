"""ข้อ 14 — 60²/100 = 36.

``check`` uses coordinates; a is the 60."""
from math import hypot

PARAMS = {'a': 60}
ANSWER = 36
VARIANTS = [{'a': 150}]


def solve(a=60):
    return a * a / hypot(a, 80)


def check(a=60):
    # lighthouse (0, 0), umbrellas (a, 0) and (0, 80)
    t = a * a / (a * a + 80 * 80)            # foot of the height on the way from (a, 0)
    x, y = a - t * a, 80 * t
    assert abs(x * -a + y * 80) < 1e-6
    return round(hypot(x - a, y), 9)

