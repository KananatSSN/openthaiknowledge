"""ข้อ 15 — The triangles ABC and F₂F₁C are similar: AB = (4/5) · 10 = 8, and AF₁ + BF₁ = AF₁ + AF₂ = 2a = 24 − 8 = 16.

``check`` bisects for a on the ellipse itself; p is the perimeter."""
from math import dist, sqrt

PARAMS = {'p': 24}
ANSWER = 16
VARIANTS = [{'p': 28}]


def solve(p=24):
    return p - 10 * 4 / 5


def check(p=24):
    def perimeter(a):
        # centre (1, 0), A = (1 − 4, h), B = (1 + 4, h)
        h = sqrt((a * a - 25) * (1 - 16 / (a * a)))
        A, B, F = (-3, h), (5, h), (-4, 0)
        C = (1, h * 5 / 9)
        assert abs(dist(B, C) / dist(B, F) - 4 / 9) < 1e-9
        return dist(A, B) + dist(A, F) + dist(B, F)
    lo, hi = 5.0001, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if perimeter(a) < p else (lo, a)
    return round(2 * lo, 9)
