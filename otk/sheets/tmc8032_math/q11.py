"""ข้อ 11 — z = cis 80°, so z³ = cis 240° with real part −1/2.

``check`` multiplies step by step; n is the power."""
from math import cos, radians, sin

PARAMS = {'n': 3}
ANSWER = -1 / 2
VARIANTS = [{'n': 6}]


def solve(n=3):
    return cos(radians(80 * n))


def check(n=3):
    z, w = complex(sin(radians(10)), cos(radians(10))), 1
    for _ in range(n):
        w *= z
    return w.real
