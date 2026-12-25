"""ข้อ 11 — n³/C(3n, 3) = 2/5 gives 4n² − 9n + 2 = 0, n = 2; exactly two colours then has probability 12/20 = 9/15.

``p`` is the given probability of one ball of each colour. ``check`` numbers the balls and lists every draw."""
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

PARAMS = {'p': Fraction(2, 5)}
ANSWER = Fraction(3, 5)
VARIANTS = [{'p': Fraction(9, 28)}, {'p': Fraction(16, 55)}, {'p': Fraction(1)}]


def solve(p):
    a, b, c = 9 * p - 2, -9 * p, 2 * p                   # 2n² = p(3n − 1)(3n − 2)
    m = a.denominator * b.denominator * c.denominator
    a, b, c = int(a * m), int(b * m), int(c * m)
    n = Fraction(-b + isqrt(b * b - 4 * a * c), 2 * a)
    if n.denominator != 1:
        return None
    n = int(n)
    return 1 - p - Fraction(3 * comb(n, 3), comb(3 * n, 3))


def check(p):
    for n in range(1, 7):
        draws = [len({b % 3 for b in d}) for d in combinations(range(3 * n), 3)]
        if Fraction(draws.count(3), len(draws)) == p:
            return Fraction(draws.count(2), len(draws))
    return None
