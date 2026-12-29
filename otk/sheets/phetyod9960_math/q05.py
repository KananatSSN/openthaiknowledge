"""ข้อ 5 — A focal chord of slope m has length 4a(1 + 1/m²) = 8 · 9/8 = 9.

``check`` finds P and Q and measures PQ."""
from math import dist, sqrt

PARAMS = {'p': 8}
ANSWER = 9
VARIANTS = [{'p': 16}]


def solve(p=8):
    return p * (1 + 1 / 8)


def check(p=8):
    m, f = 2 * sqrt(2), p / 4
    # m²(x − f)² = px
    a, b, c = m * m, -2 * m * m * f - p, m * m * f * f
    root = sqrt(b * b - 4 * a * c)
    xs = [(-b + s * root) / (2 * a) for s in (1, -1)]
    return dist(*[(x, m * (x - f)) for x in xs])
