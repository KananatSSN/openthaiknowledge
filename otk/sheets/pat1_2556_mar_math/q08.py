"""ข้อ 8 — (y − 1)² = −6(x + ½) has focus (−2, 1). A centre (4 + 3t, 3 − 2t) at equal distances from the focus and (4, 3):
13t² = (6 + 3t)² + (2 − 2t)², t = −10/7. The circle is 7x² + 7y² + 4x − 82y + 55 = 0.

The parabola is y² − 2y + 6x + G = 0. The answer is (D, E, F) of x² + y² + Dx + Ey + F = 0. ``check`` finds the focus from
the chord through it and the centre by bisection."""
import math
from fractions import Fraction

PARAMS = {'G': 4}
ANSWER = (Fraction(4, 7), Fraction(-82, 7), Fraction(55, 7))
TOL = 1e-6
VARIANTS = [{'G': 1}, {'G': 10}, {'G': -5}]


def solve(G):
    fx, fy = Fraction(1 - G, 6) - Fraction(3, 2), 1
    dx, dy = 4 - fx, 3 - fy
    # |t(3, −2)|² = |(dx + 3t, dy − 2t)|²
    t = -Fraction(dx * dx + dy * dy) / (6 * dx - 4 * dy)
    cx, cy = 4 + 3 * t, 3 - 2 * t
    return -2 * cx, -2 * cy, cx * cx + cy * cy - 13 * t * t


def check(G):
    top = (1 - G) / 6                                    # x of the vertex, where the two y values meet
    lo, hi = 0.0, 100.0                                  # the chord through the focus is 4 times its distance from the vertex
    for _ in range(100):
        d = (lo + hi) / 2
        chord = 2 * math.sqrt(1 - G - 6 * (top - d))
        lo, hi = (d, hi) if chord > 4 * d else (lo, d)
    focus = (top - lo, 1.0)
    centre = lambda t: (4 + 3 * t, 3 - 2 * t)
    gap = lambda t: math.dist(centre(t), focus) - math.dist(centre(t), (4, 3))
    a, b = -1000.0, 1000.0
    for _ in range(100):
        t = (a + b) / 2
        a, b = (t, b) if gap(t) * gap(a) > 0 else (a, t)
    x, y = centre(a)
    return -2 * x, -2 * y, x * x + y * y - math.dist((x, y), (4, 3)) ** 2
