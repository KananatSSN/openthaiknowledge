"""ข้อ 6 — 1 = |u + 2v|² = 1 + 1 + 4u · v gives u · v = −1/4.

``check`` opens the angle between u and 2v until the sum has the right length; L is |3w|."""
from math import cos, hypot, pi, sin

PARAMS = {'L': 1}
ANSWER = -1 / 4
VARIANTS = [{'L': 3 ** 0.5}]


def solve(L=1):
    return (L * L - 2) / 4


def check(L=1):
    lo, hi = 0.0, pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if hypot(1 + cos(t), sin(t)) > L else (lo, t)
    return cos(lo) / 2
