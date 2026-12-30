"""ข้อ 29 — a = 2521 and c = √(2521² − 2520²) = 71, so the perimeter is 2a + 2c = 5184 for every point.

The ratio 2 : 1 cannot occur, since PF₁/PF₂ is at most 2592/2450, but the perimeter does not depend on it. ``check`` adds
the distances for several points of the ellipse; a is the 2521, with 2520 replaced by a − 1."""
from math import cos, hypot, sin, sqrt

PARAMS = {'a': 2521}
ANSWER = 5184
VARIANTS = [{'a': 1861}]


def solve(a=2521):
    return 2 * a + 2 * round((2 * a - 1) ** 0.5)


def check(a=2521):
    c, values = sqrt(a * a - (a - 1) ** 2), set()
    for t in (0.2, 1, 2.5, 4):
        x, y = a * cos(t), (a - 1) * sin(t)
        assert abs(((a - 1) * x) ** 2 + (a * y) ** 2 - (a * (a - 1)) ** 2) < 1
        values.add(round(hypot(x - c, y) + hypot(x + c, y) + 2 * c, 6))
    assert len(values) == 1
    return values.pop()
