"""ข้อ 7 — Equal fractions count once.

``check`` compares by multiplying and keeps the reduced ones; h is the upper limit in tenths."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'h': 16}
ANSWER = 17
VARIANTS = [{'h': 13}]


def solve(h=16):
    return len({Fraction(a, b) for a, b in permutations(range(3, 10), 2) if Fraction(2, 3) < Fraction(a, b) < Fraction(h, 10)})


def check(h=16):
    good = []
    for a in range(3, 10):
        for b in range(3, 10):
            if a != b and 3 * a > 2 * b and 10 * a < h * b and all(a * d != b * c for c, d in good):
                good.append((a, b))
    return len(good)

