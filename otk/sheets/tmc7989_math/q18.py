"""ข้อ 18 — The quotient lies between √2 − 1 ≈ 0.414 (equal legs) and 0.5 (not reached), so 0.45.

``check`` runs through the shapes of the triangle; options are the five numbers."""
from math import cos, pi, sin, sqrt

PARAMS = {'options': (0.60, 0.55, 0.50, 0.45, 0.40)}
ANSWER = (0.45,)
VARIANTS = [{'options': (0.48, 0.43, 0.41)}]


def solve(options=(0.60, 0.55, 0.50, 0.45, 0.40)):
    return tuple(v for v in options if sqrt(2) - 1 <= v < 0.5)


def check(options=(0.60, 0.55, 0.50, 0.45, 0.40)):
    values = [1 / (1 + sin(t) + cos(t)) for t in (pi / 2 * k / 20000 for k in range(1, 20000))]
    return tuple(v for v in options if min(abs(v - w) for w in values) < 1e-4 and min(values) <= v <= max(values))

