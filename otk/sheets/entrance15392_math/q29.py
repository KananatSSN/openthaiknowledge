"""ข้อ 29 — AᵗBA = (a² + b²) cos 2θ, zero at θ = π/4.

``check`` multiplies out at multiples of π/12 for several a and b."""
from math import cos, pi, sin

PARAMS = {'m': 2}                               # the angle in B is mθ
ANSWER = pi / 4
VARIANTS = [{'m': 1}]


def solve(m=2):
    return pi / (2 * m)


def check(m=2):
    P = ((1, 0), (2, -3), (0.5, 4))

    def q(a, b, t):
        c, s = cos(m * t), sin(m * t)
        return a * (c * a + s * b) + b * (-s * a + c * b)
    return next(k * pi / 12 for k in range(7) if all(abs(q(a, b, k * pi / 12)) < 1e-9 for a, b in P))
