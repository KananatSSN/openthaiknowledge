"""ข้อ 4 — z = 2 cis 240°, so z⁶ = 64 cis 1440° = 64 and its conjugate is the same.

``check`` multiplies out."""
from math import cos, pi, sqrt

PARAMS = {'n': 6}
ANSWER = 128
VARIANTS = [{'n': 3}, {'n': 4}]


def solve(n=6):
    return round(2 ** (n + 1) * cos(4 * pi * n / 3), 9)


def check(n=6):
    z, w = complex(-1, -sqrt(3)), complex(-1, sqrt(3))
    p = q = 1
    for _ in range(n):
        p, q = p * z, q * w
    return round((p + q).real, 9)
