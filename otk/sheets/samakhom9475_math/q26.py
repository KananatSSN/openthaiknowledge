"""ข้อ 26 — w(z₁ + z₂) = 3 − 4i with z₁ + z₂ = 2 − i, so w = 2 − i.

``check`` solves the quadratic and tests both roots; k multiplies the two given products."""
from cmath import sqrt

PARAMS = {'k': 1}
ANSWER = (2, -1)
VARIANTS = [{'k': 3}]


def solve(k=1):
    w = k * complex(3, -4) / complex(2, -1)
    return w.real, w.imag


def check(k=1):
    b, d = complex(-2, 1), complex(3, -1)
    root = sqrt(b * b - 4 * d)
    for r, other in (((-b + root) / 2, (-b - root) / 2), ((-b - root) / 2, (-b + root) / 2)):
        w = k * complex(3, 1) / r
        if abs(other * w - k * complex(0, -5)) < 1e-9:
            return round(w.real, 9), round(w.imag, 9)
    raise ValueError('no w')
