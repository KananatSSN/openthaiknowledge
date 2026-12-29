"""ข้อ 6 — every point of the ellipse has AF₁ + AF₂ = 2a, so the two points give 4a.

``check`` finds A, B and the foci and measures the four distances. The line y = x passes through the centre (1, 1)."""
from math import hypot, sqrt

PARAMS = {'a2': 9, 'b2': 4}
ANSWER = 12
VARIANTS = [{'a2': 25, 'b2': 9}, {'a2': 16, 'b2': 7}]


def solve(a2=9, b2=4):
    return 4 * sqrt(max(a2, b2))


def check(a2=9, b2=4):
    t = sqrt(1 / (1 / a2 + 1 / b2))
    c = sqrt(a2 - b2)
    return sum(hypot(1 + s * t - (1 + f * c), s * t) for s in (1, -1) for f in (1, -1))
