"""ข้อ 29 — A¹⁶ turns by 16θ: 16θ₁ = 2π and 16θ₂ = π give (π/8, π/16), which is not listed.

``check`` multiplies the matrices for multiples of π/64."""
from math import cos, pi, sin

PARAMS = {'zero': False}                        # θ = 0 is allowed
ANSWER = '4'
VARIANTS = [{'zero': True}]


def solve(zero=False):
    return '2' if zero else '4'


def check(zero=False):
    def power(t):
        a, b = 1.0, 0.0                         # the first row (cos, sin)
        for _ in range(16):
            a, b = a * cos(t) - b * sin(t), a * sin(t) + b * cos(t)
        return a, b
    first = {}
    for k in range(0 if zero else 1, 65):
        a, b = power(k * pi / 64)
        if abs(b) < 1e-9 and abs(abs(a) - 1) < 1e-9:
            first.setdefault(round(a), k)
    return {(4, 0): '1', (0, 4): '2', (4, 4): '3'}.get((first[1], first[-1]), '4')
