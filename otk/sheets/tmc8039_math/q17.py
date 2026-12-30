"""ข้อ 17 — AB · BC = (8.5² − 6.5²)/2 = 15 and CD · DA = (6.5² − 1.5²)/2 = 20, so the area is 7.5 + 10 = 17.5.

``check`` finds the sides; s is AB + BC."""
from math import sqrt

PARAMS = {'s': 8.5}
ANSWER = 17.5
TOL = 1e-6
VARIANTS = [{'s': 9.1}]


def solve(s=8.5):
    return (s * s - 6.5 ** 2) / 4 + (6.5 ** 2 - 1.5 ** 2) / 4


def check(s=8.5):
    gap = sqrt(2 * 6.5 ** 2 - s * s)                        # BC − AB
    ab, bc = (s - gap) / 2, (s + gap) / 2
    lo, hi = 0.0, 6.5
    for _ in range(100):
        da = (lo + hi) / 2
        lo, hi = (da, hi) if da * da + (da + 1.5) ** 2 < 6.5 ** 2 else (lo, da)
    return ab * bc / 2 + lo * (lo + 1.5) / 2

