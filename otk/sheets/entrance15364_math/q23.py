"""ข้อ 23 — 3u · CB = 1/2 + 2 and |3u|² = 4 + 4 + 2 = 10, so cos θ = (5/2)/√10.

``check`` places the triangle on axes."""
from math import hypot, sqrt

PARAMS = {'a': 1, 'b': 2, 'c': 0.25}
ANSWER = 0.7905694150420949
VARIANTS = [{'c': 0.5}, {'b': 3}]


def solve(a=1, b=2, c=0.25):
    dot = a * b * c
    return (dot + 2 * a * a) / (a * sqrt(b * b + 4 * dot + 4 * a * a))


def check(a=1, b=2, c=0.25):
    ux, uy = (b * c + 2 * a) / 3, b * sqrt(1 - c * c) / 3
    return ux / hypot(ux, uy)
