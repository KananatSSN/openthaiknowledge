"""ข้อ 20 — Each chord is 2 sin 0.5°, so S = 180 sin 0.5° ≈ 1.571.

``check`` adds the distances; n is the last index."""
from math import cos, hypot, radians, sin

PARAMS = {'n': 90}
ANSWER = 180 * sin(radians(0.5))
VARIANTS = [{'n': 60}]


def solve(n=90):
    return 2 * n * sin(radians(0.5))


def check(n=90):
    t = [(cos(radians(k)), sin(radians(k))) for k in range(n + 1)]
    return sum(hypot(a - c, b - d) for (a, b), (c, d) in zip(t, t[1:]))
