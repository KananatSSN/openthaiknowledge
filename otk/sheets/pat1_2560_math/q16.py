"""ข้อ 16 — (y + 4)² = 24x has directrix x = −6. The focus is (−2, 3), so (y − 3)² = 8(x + 4), which passes through (4, −5).

The second parabola is y² + Ey − Dx + E²/4 = 0; the focus is on x + 2y = s and the axis is y = ``axis``. The answer lists
the choices on P. ``check`` compares each point's distance to the focus with its distance to the directrix, which it finds
from the second parabola's own points."""
import math
from fractions import Fraction

PARAMS = {'E': 8, 'D': 24, 's': 4, 'axis': 3, 'points': ((-7, 1), (-4, 0), (1, -1), (2, -4), (4, -5))}
ANSWER = (5,)
VARIANTS = [{'axis': 1}, {'D': 8, 's': 6}, {'s': 2, 'points': ((-5, 3), (-4, 7), (-5, 0), (3, 9), (-4, -1))}]


def solve(E, D, s, axis, points):
    line = -Fraction(D, 4)
    focus = s - 2 * axis
    p2 = focus - line                                    # (y − axis)² = 2·p2·(x − vertex)
    vertex = (focus + line) / 2
    return tuple(i for i, (x, y) in enumerate(points, 1) if (y - axis) ** 2 == 2 * p2 * (x - vertex))


def check(E, D, s, axis, points):
    at = lambda y: ((y * y + E * y + E * E / 4) / D, y)
    y0 = -E / 2
    half = next(h / 1000 for h in range(1, 10 ** 6) if at(y0 + h / 1000)[0] * 2 >= h / 1000)  # end of the latus rectum
    line = -at(y0 + half)[0]
    focus = (s - 2 * axis, axis)
    return tuple(i for i, (x, y) in enumerate(points, 1) if abs(math.dist((x, y), focus) - abs(x - line)) < 1e-9)
