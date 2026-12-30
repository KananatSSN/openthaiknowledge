"""ข้อ 4 — ∠B + ∠C = 2(18° + 25°) = 86°, so ∠A = 94°.

``check`` finds the incentre from a triangle with coordinates; c is ∠ICB."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'c': 25}
ANSWER = 94
VARIANTS = [{'c': 20}]


def solve(c=25):
    return 180 - 2 * (18 + c)


def check(c=25):
    def cross(p, q):                                        # rays from B = (0, 0) and C = (1, 0)
        u, v = sin(radians(p)) / cos(radians(p)), sin(radians(q)) / cos(radians(q))
        x = v / (u + v)
        return x, u * x
    A = cross(36, 2 * c)
    x, y = cross(18, c)
    # the distances of the point to the three sides must agree
    n = hypot(*A)
    m = hypot(A[0] - 1, A[1])
    assert abs(abs(A[1] * x - A[0] * y) / n - y) < 1e-9 and abs(abs(A[1] * (x - 1) - (A[0] - 1) * y) / m - y) < 1e-9
    return round(degrees(acos((-A[0] * (1 - A[0]) + A[1] * A[1]) / n / m)), 6)
