"""ข้อ 13 — (1 − i)/(1 + i) = −i, so Z₁ = i; Z₂ = 2 − i; |−i + (2 + i)/5| = 2/√5 and the value is 6.

``check`` computes with complex numbers."""
from math import hypot, sqrt

PARAMS = {'e': 2547}
ANSWER = 6
VARIANTS = [{'e': 2545}]


def solve(e=2547):
    im = (0, -1, 0, 1)[e % 4]
    re = (1, 0, -1, 0)[e % 4]
    return 3 * sqrt(5) * hypot(re + 2 / 5, -im + 1 / 5)


def check(e=2547):
    q, z1 = (1 - 1j) / (1 + 1j), 1
    for _ in range(e % 8):
        z1 *= q
    z2 = 2 * (1j) ** (2004 % 4) - 1j
    return 3 * sqrt(5) * abs(z1.conjugate() + 1 / z2)
