"""ข้อ 29 — The triangle is 8, 10, 12.

``check`` measures the angles of many triangles; d is the step 2."""
from math import acos, degrees

PARAMS = {'d': 2}
ANSWER = 12
VARIANTS = [{'d': 3}]


def solve(d=2):
    return 6 * d


def check(d=2):
    def angle(x, y, z):                      # opposite z
        return degrees(acos((x * x + y * y - z * z) / (2 * x * y)))
    return next(a + d for a in range(2 * d + 1, 200) if abs(angle(a, a - d, a + d) - 2 * angle(a, a + d, a - d)) < 1e-9)

