"""ข้อ 20 — cos θ cos(θ + 120°) cos(θ + 240°) = cos 3θ/4, so the product is Re(z³)/4 = 5.

``check`` finds the three roots; r is the real part of z³."""
from cmath import exp, phase
from math import pi

PARAMS = {'r': 20}
ANSWER = 5
VARIANTS = [{'r': 12}]


def solve(r=20):
    return r / 4


def check(r=20):
    w, out = complex(r, 20), 1
    for k in range(3):
        out *= (abs(w) ** (1 / 3) * exp(1j * (phase(w) + 2 * pi * k) / 3)).real
    return round(out, 9)
