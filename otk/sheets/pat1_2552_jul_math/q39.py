"""ข้อ 39 — C(8, 2) + C(6, 2) + C(4, 2) = 49 of C(18, 2) = 153 draws.

``pairs`` are the numbers of pairs. ``check`` draws the socks one after the other."""
from fractions import Fraction
from math import comb

PARAMS = {'pairs': (4, 3, 2)}
ANSWER = Fraction(49, 153)
VARIANTS = [{'pairs': (1, 1)}, {'pairs': (5, 5)}, {'pairs': (1, 2, 3, 4)}]


def solve(pairs):
    return Fraction(sum(comb(2 * k, 2) for k in pairs), comb(2 * sum(pairs), 2))


def check(pairs):
    n = 2 * sum(pairs)
    return sum(Fraction(2 * k, n) * Fraction(2 * k - 1, n - 1) for k in pairs)
