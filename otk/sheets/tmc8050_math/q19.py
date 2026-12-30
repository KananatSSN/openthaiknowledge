"""ข้อ 19 — z = cis 87°, and 20 · 87° = 1740° ≡ 300°: 1/2 − (√3/2)i.

``check`` multiplies step by step; n is the power."""
from math import cos, radians, sin

PARAMS = {'n': 20}
ANSWER = (1 / 2, -3 ** 0.5 / 2)
VARIANTS = [{'n': 10}]


def solve(n=20):
    t = radians(87 * n % 360)
    return cos(t), sin(t)


def check(n=20):
    z, w = complex(sin(radians(3)), cos(radians(3))), 1
    for _ in range(n):
        w *= z
    return round(w.real, 10), round(w.imag, 10)
