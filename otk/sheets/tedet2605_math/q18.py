"""ข้อ 18 — 33/67 ≈ 0.49 is the only reduced one from 0.45 to 0.55.

``check`` tests all fractions; s is the 100."""
from fractions import Fraction
from math import floor, gcd

PARAMS = {'s': 100}
ANSWER = 34
VARIANTS = [{'s': 42}]


def solve(s=100):
    out = [s - 2 * n for n in range(1, s) if gcd(n, s) == 1 and 45 * (s - n) <= 100 * n < 55 * (s - n)]
    return out[0] if len(out) == 1 else None


def check(s=100):
    out = []
    for n in range(1, s):
        f = Fraction(n, s - n)
        if f.numerator == n and floor(10 * f + Fraction(1, 2)) == 5:
            out.append(f.denominator - f.numerator)
    return out[0] if len(out) == 1 else None

