"""ข้อ 24 — (z₁ + z₂)z̄₃ = −1 + 7i has the size √50 = 5|z₃|, so |sum|² = 25 + 2 + 2(−1) = 25.

``check`` picks z₃ on its circle and computes the others; s is |z₁ + z₂|."""
from math import cos, sin, sqrt

PARAMS = {'s': 5}
ANSWER = 5
VARIANTS = [{'s': 10}]


def solve(s=5):
    return sqrt(s * s + 50 / (s * s) - 2)


def check(s=5):
    values = set()
    for t in (0, 1, 2.5):
        z3 = sqrt(50) / s * complex(cos(t), sin(t))
        z1, z2 = complex(1, 3) / z3.conjugate(), complex(-2, 4) / z3.conjugate()
        assert abs(abs(z1 + z2) - s) < 1e-9
        values.add(round(abs(z1 + z2 + z3), 9))
    assert len(values) == 1
    return values.pop()
