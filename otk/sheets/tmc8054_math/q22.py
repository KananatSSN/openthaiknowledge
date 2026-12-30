"""ข้อ 22 — With ∠E = t the isosceles triangles give ∠ACB = ∠ABC = 3t and ∠CDE = 180° − 2t = 10t, so t = 15° and ∠BAE = 180° − 4t = 120°.

``check`` builds the figure with coordinates; k is the 10."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'k': 10}
ANSWER = 120
TOL = 1e-6
VARIANTS = [{'k': 6}]


def solve(k=10):
    return 180 - 4 * 180 / (k + 2)


def check(k=10):
    def figure(t):
        # E(0, 0), D(1, 0), C on the ray with the angle t, A on the line ED, B on the line EC
        c = (2 * cos(radians(t)) ** 2, 2 * cos(radians(t)) * sin(radians(t)))
        a = (2 * c[0] - 1, 0.0)
        foot = a[0] * cos(radians(t))
        s = 2 * foot - 2 * cos(radians(t))
        b = (s * cos(radians(t)), s * sin(radians(t)))
        return a, b, c
    lo, hi = 0.1, 44.0
    for _ in range(200):
        t = (lo + hi) / 2
        a, b, c = figure(t)
        cde = 180 - degrees(atan2(c[1], c[0] - 1))
        lo, hi = (t, hi) if cde > k * t else (lo, t)
    a, b, c = figure(lo)
    return degrees(atan2(b[1], a[0] - b[0]))

