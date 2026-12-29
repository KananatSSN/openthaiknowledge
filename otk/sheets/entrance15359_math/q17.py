"""ข้อ 17 — with t = arccos x: tan t = −√3 gives t = 2π/3 and x = −1/2, so x sin 2t = (−1/2)(−√3/2).

``square`` is tan² t and ``sign`` its sign. ``check`` uses x sin 2t = 2x²√(1 − x²) with x² = 1/(1 + tan² t)."""
from math import atan, cos, pi, sin, sqrt

PARAMS = {'square': 3, 'sign': -1}
ANSWER = 0.4330127018922193
VARIANTS = [{'square': 1}, {'square': 8, 'sign': 1}]


def solve(square=3, sign=-1):
    t = atan(sign * sqrt(square)) % pi
    return cos(t) * sin(2 * t)


def check(square=3, sign=-1):
    x2 = 1 / (1 + square)
    return 2 * x2 * sqrt(1 - x2)
