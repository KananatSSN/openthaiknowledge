"""ข้อ 9 — r³ = 12/96 = 1/8, r = 1/2, and the sum is 96/(1 − 1/2) = 192.

The answer is the infinite sum from a₁ and a_k. ``check`` adds terms until they are negligible."""

from fractions import Fraction

PARAMS = {'a1': 96, 'k': 4, 'ak': 12}
ANSWER = 192
TOL = 1e-9
VARIANTS = [{'k': 3, 'ak': 24}, {'a1': 81, 'k': 5, 'ak': 1}, {'a1': 64, 'k': 4, 'ak': -1}]


def solve(a1=96, k=4, ak=12):
    q = Fraction(ak, a1)
    r = next(Fraction(s * p, t) for t in range(1, 20) for p in range(0, t) for s in (1, -1)
             if Fraction(s * p, t) ** (k - 1) == q)
    return a1 / (1 - r)


def check(a1=96, k=4, ak=12):
    r = (abs(ak / a1)) ** (1 / (k - 1)) * (1 if ak / a1 > 0 or (k - 1) % 2 == 0 else -1)
    total, t = 0.0, float(a1)
    while abs(t) > 1e-15:
        total += t
        t *= r
    return total
