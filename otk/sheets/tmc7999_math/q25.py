"""ข้อ 25 — With u + v = √3 and u³ + v³ = 2√3, uv = 1/3, so 3 − x = 1/27, x = 80/27 and a + b = 107.

``check`` finds x numerically; k multiplies the √3 on the right."""
from fractions import Fraction
from math import sqrt

PARAMS = {'k': Fraction(1)}
ANSWER = 107
VARIANTS = [{'k': Fraction(1, 2)}]


def solve(k=Fraction(1)):
    uv = (3 * k ** 3 - 2) / (3 * k)                         # from (k√3)³ = 2√3 + 3uv · k√3
    x = 3 - uv ** 3
    return x.numerator + x.denominator


def check(k=Fraction(1)):
    def left(x):
        r = sqrt(x)
        u, v = sqrt(3) + r, sqrt(3) - r
        return u ** (1 / 3) + (v ** (1 / 3) if v >= 0 else -(-v) ** (1 / 3))
    lo, hi = 0.0, 500.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) > float(k) * sqrt(3) else (lo, x)
    f = Fraction(lo).limit_denominator(2000)
    return f.numerator + f.denominator

