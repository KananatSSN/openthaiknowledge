"""ข้อ 37 — The angles add to −20° + 50° + 30° = 60°, so p = cos 60° + i sin 60° and n = 6.

``check`` multiplies complex numbers for a chosen θ."""
from math import cos, gcd, pi, sin, sqrt

PARAMS = {'deg': 50}
ANSWER = 6
VARIANTS = [{'deg': 80}]


def solve(deg=50):
    angle = deg - 20 + 30
    return 360 // gcd(360, angle)


def check(deg=50):
    def cis(d):
        return complex(cos(d * pi / 180), sin(d * pi / 180))
    p = 4 * cis(37) * cis(-20) * cis(-37) * cis(deg) * complex(2 * sqrt(3), 2) / 16
    n, z = 1, p
    while abs(z - 1) > 1e-9:
        n, z = n + 1, z * p
    return n
