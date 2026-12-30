"""ข้อ 9 — Both sides are x wherever arcsin x exists, that is on [−1, 1]. The answer lists the ends.

The key prints [−π/2, 1], where arcsin x does not exist for x < −1. ``check`` tests a net of numbers; k is a factor of x
in arcsin(kx) and sin(kx)."""
from math import asin, sin

PARAMS = {'k': 1}
ANSWER = (-1, 1)
VARIANTS = [{'k': 0.5}]


def solve(k=1):
    return -1 / k, 1 / k


def check(k=1):
    good = []
    for j in range(-320, 321):
        x = j / 64
        try:
            if abs(sin(asin(k * x)) - asin(sin(k * x))) < 1e-12:
                good.append(x)
        except ValueError:
            continue
    assert len(good) == (max(good) - min(good)) * 64 + 1
    return min(good), max(good)
