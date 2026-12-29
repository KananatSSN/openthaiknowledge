"""ข้อ 59 — the half height is 3/2, so c = √7/2 and 9/k = 9/4 + 7/4.

``check`` finds k by halving the area of the triangle."""
from fractions import Fraction as F

PARAMS = {'n': 7}                               # the area is 3√n/4
ANSWER = 2.25
VARIANTS = [{'n': 27}, {'n': 3}]


def solve(n=7):
    return F(36, 9 + n)


def check(n=7):
    top = max(k / 4 for k in range(-40, 41) if 4 * (k / 4) ** 2 - k == 8)       # where x = 0
    lo, hi = 1e-3, 4.0                          # below 4 the foci lie on a level line
    for _ in range(200):
        k = (lo + hi) / 2
        c = (9 / k - 9 / 4) ** 0.5
        lo, hi = (k, hi) if c * (top - 0.5) > 3 * n ** 0.5 / 4 else (lo, k)
    return lo
