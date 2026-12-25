"""ข้อ 28 — z₁, z₂ and 0 make an equilateral triangle with side 1, so |z₁ + 2z₂|² = 1 + 2 + 4 = 7: √7.

The key prints 7, which is the square. ``d`` is the 1 and ``m`` the 2. ``check`` solves the quadratic for z₁/z₂."""
import cmath
import math

PARAMS = {'d': 1, 'm': 2}
ANSWER = math.sqrt(7)
VARIANTS = [{'d': 3}, {'m': -1}, {'d': 2, 'm': 5}]


def solve(d, m):
    return d * math.sqrt(1 + m + m * m)


def check(d, m):
    out = []
    for s in (1, -1):
        r = (1 + s * cmath.sqrt(-3)) / 2                  # r² − r + 1 = 0
        z2 = d / abs(r - 1)
        z1 = r * z2
        assert abs(z1 * z1 + z2 * z2 - z1 * z2) < 1e-9
        out.append(abs(z1 + m * z2))
    return out[0] if abs(out[0] - out[1]) < 1e-9 else None
