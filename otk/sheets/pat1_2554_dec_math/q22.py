"""ข้อ 22 — the s.d. is 2.5, so 30 − B = 0.8·2.5 = 2 and B = 28. (The mean, 25, is not needed.)

``var`` is the variance, ``A`` the 30 and ``gap`` the 0.8. ``check`` tries scores for B."""
from fractions import Fraction
from math import isqrt

PARAMS = {'var': Fraction(25, 4), 'A': 30, 'gap': Fraction(4, 5)}
ANSWER = 28
VARIANTS = [{'gap': Fraction(6, 5)}, {'var': 100}, {'A': 20, 'gap': -2}]


def solve(var, A, gap):
    var = Fraction(var)
    return A - gap * Fraction(isqrt(var.numerator), isqrt(var.denominator))


def check(var, A, gap):
    mean = Fraction(1125, 45)
    sd = float(var) ** 0.5
    z = lambda x: (x - mean) / sd
    return next(Fraction(k, 10) for k in range(-500, 1000) if abs(z(A) - z(Fraction(k, 10)) - float(gap)) < 1e-9)
