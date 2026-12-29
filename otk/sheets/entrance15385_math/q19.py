"""ข้อ 19 — √2/z₁ = 1 − i, so conj(z₂) = 2 − i − 1 + i = 1.

``check`` multiplies z₁ out and divides."""
from math import cos, pi, sin, sqrt

PARAMS = {'w': (2, 1)}
ANSWER = 1                                      # z₂ is real
VARIANTS = [{'w': (3, 1)}, {'w': (0, 1)}]


def solve(w=(2, 1)):
    assert w[1] == 1
    return w[0] - 1


def check(w=(2, 1)):
    z = 1
    for _ in range(4):
        z *= complex(cos(pi / 16), sin(pi / 16))
    v = (complex(*w).conjugate() - sqrt(2) / z).conjugate()
    assert abs(v.imag) < 1e-9
    return v.real
