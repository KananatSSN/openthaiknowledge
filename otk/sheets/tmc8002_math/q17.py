"""ข้อ 17 — n!/nⁿ = 3/32 for n = 4: 24/256.

``check`` lists the functions; the fraction is p/q."""
from fractions import Fraction
from itertools import product
from math import factorial

PARAMS = {'p': 3, 'q': 32}
ANSWER = 4
VARIANTS = [{'p': 24, 'q': 625}]


def solve(p=3, q=32):
    return next(n for n in range(1, 50) if factorial(n) * q == p * n ** n)


def check(p=3, q=32):
    for n in range(1, 7):
        functions = list(product(range(n), repeat=n))
        if Fraction(sum(len(set(f)) == n for f in functions), len(functions)) == Fraction(p, q):
            return n
    raise ValueError('no n')
