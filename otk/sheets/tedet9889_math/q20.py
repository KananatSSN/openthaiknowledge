"""ข้อ 20 — The string has 8/9 · 3/4 = 2/3 of the length, so the frequency is 3/2. The answer is the pair (numerator, denominator).

``check`` goes from the frequency of เร; r is the 3 of 4 : 3."""
from fractions import Fraction
from math import gcd

PARAMS = {'r': 3}
ANSWER = (3, 2)
VARIANTS = [{'r': 2}]


def solve(r=3):
    x = 1 / (Fraction(8, 9) * Fraction(r, 4))
    return (x.numerator, x.denominator)


def check(r=3):
    n, d = 9 * 4, 8 * r
    g = gcd(n, d)
    return (n // g, d // g)

