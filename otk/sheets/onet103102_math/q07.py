"""ข้อ 7 — 22/7 · 28 = 88.

``check`` walks along many short chords; d is the 28."""
from math import pi, sin

PARAMS = {'d': 28}
ANSWER = 88
TOL = 1e-09
VARIANTS = [{'d': 42}]


def solve(d=28):
    return 22 * d // 7


def check(d=28):
    n = 100000
    return round(n * 2 * sin(pi / n) * d / 2 * (22 / 7) / pi, 3)

