"""ข้อ 31 — A⁴ turns by 4θ, and −I turns by 180°.

``check`` multiplies the matrix for each option."""
from math import cos, radians, sin

PARAMS = {'n': 4}
ANSWER = '3'
VARIANTS = [{'n': 2}]


def solve(n=4):
    return ', '.join(str(i) for i, d in enumerate((0, 30, 45, 90), 1) if n * d % 360 == 180) or '5'


def check(n=4):
    ok = []
    for i, d in enumerate((0, 30, 45, 90), 1):
        c, s = cos(radians(d)), sin(radians(d))
        p = (1, 0, 0, 1)
        for _ in range(n):
            p = (p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2] * c - p[3] * s, p[2] * s + p[3] * c)
        if abs(p[0] + 1) + abs(p[1]) + abs(p[2]) + abs(p[3] + 1) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok) or '5'
