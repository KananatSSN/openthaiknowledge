"""ข้อ 19 — 2 cos(x − π/6) > 0 for −π/3 < x < 2π/3.

``check`` tests multiples of π/12."""
from math import cos, pi, sin, sqrt

PARAMS = {'s': 1}                               # √3 cos x + s·sin x
ANSWER = '2'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '2' if s > 0 else '3'


def check(s=1):
    opts = (lambda k: k < -4 or k > 8, lambda k: -4 < k < 8, lambda k: -8 < k < 4, lambda k: -4 < k < 4)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(
        (sqrt(3) * cos(k * pi / 12) + s * sin(k * pi / 12) > 1e-9) == o(k) for k in range(-12, 13)))
