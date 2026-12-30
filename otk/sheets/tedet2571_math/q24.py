"""ข้อ 24 — Counts the triples by the remainders of the cards on division by 3.

``check`` lists the ordered draws; n is the number of cards 8."""
from fractions import Fraction
from itertools import permutations
from math import comb

PARAMS = {'n': 8}
ANSWER = 19
VARIANTS = [{'n': 7}]


def solve(n=8):
    c = [sum(k % 3 == r for k in range(1, n + 1)) for r in range(3)]
    good = c[0] * c[1] * c[2] + sum(comb(k, 3) for k in c)
    p = Fraction(good, comb(n, 3))
    return p.numerator + p.denominator


def check(n=8):
    draws = [100 * a + 10 * b + c for a, b, c in permutations(range(1, n + 1), 3)]
    p = Fraction(sum(x % 3 == 0 for x in draws), len(draws))
    return p.numerator + p.denominator

