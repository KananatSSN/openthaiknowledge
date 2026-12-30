"""ข้อ 8 — 3/7 · 2/5 = 6/35. The answer is the pair (numerator, denominator).

``check`` lists the pairs of dresses; r is the number of red ones."""
from fractions import Fraction
from math import gcd

PARAMS = {'r': 4}
ANSWER = (6, 35)
VARIANTS = [{'r': 5}]


def solve(r=4):
    p = Fraction(3, 3 + r) * Fraction(2, 5)
    return (p.numerator, p.denominator)


def check(r=4):
    pairs = [x + y for x in 'r' * r + 'www' for y in 'bbbww']
    n = pairs.count('ww')
    g = gcd(n, len(pairs))
    return (n // g, len(pairs) // g)

