"""ข้อ 2.3 — a pipe of length L = 20 with outer radius R and thickness R/5 (inner radius 4R/5), total surface (both curved faces and the two
ring ends) 2πL(R + r) + 2π(R² − r²) = (3672/25)π: 72R + 0.72R² = 146.88, R = 2; volume πL(R² − r²) = (144/5)π, m + n = 149.

The answer is m + n. ``solve`` solves the quadratic in R exactly; ``check`` bisects on the surface area and reads the volume as a fraction.
"""

import math
from fractions import Fraction

PARAMS = {"S": Fraction(3672, 25), "L": 20, "t": Fraction(1, 5)}
ANSWER = 149
VARIANTS = [{"S": Fraction(378)}, {"S": Fraction(1818, 25)}, {"L": 10, "S": Fraction(1872, 25)}]


def solve(S=Fraction(3672, 25), L=20, t=Fraction(1, 5)):
    k = 1 - t                                    # r = kR
    a, b = 2 * (1 - k * k), 2 * L * (1 + k)      # a R² + b R = S
    disc = b * b + 4 * a * S
    root = Fraction(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
    if root * root != disc:
        return None
    R = (-b + root) / (2 * a)
    V = L * (1 - k * k) * R * R
    return V.numerator + V.denominator


def check(S=Fraction(3672, 25), L=20, t=Fraction(1, 5)):
    k = 1 - float(t)
    lo, hi = 0.0, 1e4
    for _ in range(200):
        R = (lo + hi) / 2
        area = 2 * L * (R + k * R) + 2 * (R * R - (k * R) ** 2)
        lo, hi = (R, hi) if area < float(S) else (lo, R)
    V = Fraction(L * (1 - k * k) * R * R).limit_denominator(1000)
    return V.numerator + V.denominator
