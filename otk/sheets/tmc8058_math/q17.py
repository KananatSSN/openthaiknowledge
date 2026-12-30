"""ข้อ 17 — sin(B + 90°) = cos B = 2 sin B gives tan B = 1/2, and sin C = cos 2B = 3/5.

``check`` finds B by bisection on the ratio of the sides; k is the ratio 2."""
from math import pi, sin

PARAMS = {'k': 2}
ANSWER = 3 / 5
VARIANTS = [{'k': 3}]


def solve(k=2):
    return (k * k - 1) / (k * k + 1)


def check(k=2):
    lo, hi = 1e-9, pi / 4
    for _ in range(100):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if sin(B + pi / 2) / sin(B) > k else (lo, B)
    return sin(pi - lo - (lo + pi / 2))
