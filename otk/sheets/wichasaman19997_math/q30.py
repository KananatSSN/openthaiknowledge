"""ข้อ 30 — only {−2, −1, 1, 2} can be singular (a 0 makes one diagonal product 0 and the other not), and of its
three pairings into diagonals two have equal products, so 2 of 15 equally likely pairings are singular: 13/15.

The answer is P(det ≠ 0) when four distinct members of S fill the matrix at random. ``solve`` counts sets
and diagonal pairings; ``check`` lists every ordered matrix and row-reduces it."""

from fractions import Fraction
from itertools import combinations, permutations

PARAMS = {'S': (-2, -1, 0, 1, 2)}
ANSWER = Fraction(13, 15)
VARIANTS = [{'S': (1, 2, 3, 4, 6)}, {'S': (-3, -1, 0, 1, 3, 9)}, {'S': (1, 2, 4, 8)}]


def solve(S=(-2, -1, 0, 1, 2)):
    good = total = 0
    for quad in combinations(S, 4):
        a = quad[0]
        for b in quad[1:]:                         # a's diagonal partner
            c, d = (x for x in quad[1:] if x != b)
            total += 1
            good += a * b != c * d
    return Fraction(good, total)


def _rank2(m):
    (a, b), (c, d) = m
    if a == 0:
        if c == 0:
            return False
        (a, b), (c, d) = (c, d), (a, b)
    return d - Fraction(c, a) * b != 0              # second pivot after elimination


def check(S=(-2, -1, 0, 1, 2)):
    mats = [((p[0], p[1]), (p[2], p[3])) for p in permutations(S, 4)]
    return Fraction(sum(1 for m in mats if _rank2(m)), len(mats))
