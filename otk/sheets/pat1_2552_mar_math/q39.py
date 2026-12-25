"""ข้อ 39 — 1/C(2n, n) = 1/20 gives n = 3, and one even number: 3·3/20 = 9/20.

20 is ``q``. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'q': 20}
ANSWER = Fraction(9, 20)
VARIANTS = [{'q': 6}, {'q': 70}, {'q': 252}]


def solve(q):
    n = next(n for n in range(1, 50) if comb(2 * n, n) == q)
    return Fraction(n * n, q)


def check(q):
    for n in range(1, 8):
        draws = list(combinations(range(1, 2 * n + 1), n))
        if q * sum(all(v % 2 == 0 for v in d) for d in draws) == len(draws):
            return Fraction(sum(sum(v % 2 == 0 for v in d) == 1 for d in draws), len(draws))
    return None
