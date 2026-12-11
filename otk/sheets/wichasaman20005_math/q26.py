"""ข้อ 26 — 9 entries of ±1 sum to 3 exactly when six are +1: C(9, 6)/2⁹ = 84/512 = 21/2⁷.

n × n matrices, target sum s. ``check`` lists every matrix."""
import itertools
import math
from fractions import Fraction

PARAMS = {'n': 3, 's': 3}
ANSWER = Fraction(21, 128)
VARIANTS = [{'s': 1}, {'n': 2, 's': 0}, {'s': 9}]


def solve(n=3, s=3):
    N = n * n
    if (N + s) % 2 or abs(s) > N:
        return Fraction(0)
    return Fraction(math.comb(N, (N + s) // 2), 2 ** N)


def check(n=3, s=3):
    hits = sum(1 for m in itertools.product((-1, 1), repeat=n * n) if sum(m) == s)
    return Fraction(hits, 2 ** (n * n))
