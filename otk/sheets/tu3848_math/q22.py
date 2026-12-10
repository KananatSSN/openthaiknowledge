"""ข้อ 22 — p + q + r = 0 for the differences gives Σp² = −2e₂, Σp³ = 3e₃, Σp⁴ = 2e₂², Σp⁵ = −5e₂e₃, so the value is −6e₂/5 = (6/5)(185/2)
= 111.

The answer is the value. ``check`` picks differences with the given square sum and computes directly."""

from fractions import Fraction

PARAMS = {'s2': 185}
ANSWER = 111
VARIANTS = [{'s2': 100}, {'s2': 50}, {'s2': 370}]
TOL = 1e-6


def solve(s2=185):
    v = Fraction(6, 5) * Fraction(s2, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(s2=185):
    import math
    p, q = 1.0, 2.7
    r = -p - q
    k = math.sqrt(s2 / (p * p + q * q + r * r))
    p, q, r = p * k, q * k, r * k
    P = lambda n: p ** n + q ** n + r ** n
    v = P(3) * P(4) / P(5)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
