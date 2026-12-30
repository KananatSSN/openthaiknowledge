"""ข้อ 130 — 2x̄ − x³ = 4(cos 3π/8 + i sin 3π/8), so z = 2²⁰⁻²⁵ cis(15π/4) = (1 − i)/(32√2).

``check`` multiplies complex numbers; n is the power 10, with 2²⁵ kept."""
from math import cos, pi, sin, sqrt

PARAMS = {'n': 10}
ANSWER = (1 / (32 * sqrt(2)), -1 / (32 * sqrt(2)))
VARIANTS = [{'n': 12}]


def solve(n=10):
    r = 4.0 ** n / 2 ** 25
    return r * cos(3 * n * pi / 8), r * sin(3 * n * pi / 8)


def check(n=10):
    x = complex(sqrt(2) * cos(pi / 8), -sqrt(2) * sin(pi / 8))
    w, out = 2 * x.conjugate() - x * x * x, 1
    for _ in range(n):
        out *= w
    out /= 2 ** 25
    return out.real, out.imag
