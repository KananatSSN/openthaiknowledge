"""ข้อ 23 — Pairs of different flavours: (8·4 + 8·6 + 4·6)/C(18, 2) = 104/153.

``check`` lists the ordered draws of Alice and Charlie."""
import math
from fractions import Fraction
from itertools import permutations

PARAMS = {'counts': (8, 4, 6)}
ANSWER = Fraction(104, 153)
VARIANTS = [{'counts': (5, 5, 5)}, {'counts': (3, 7)}, {'counts': (2, 3, 4, 1)}]


def solve(counts=(8, 4, 6)):
    n = sum(counts)
    return Fraction((n * n - sum(c * c for c in counts)) // 2, math.comb(n, 2))


def check(counts=(8, 4, 6)):
    box = [k for k, c in enumerate(counts) for _ in range(c)]
    draws = [a != b for a, b in permutations(box, 2)]
    return Fraction(sum(draws), len(draws))
