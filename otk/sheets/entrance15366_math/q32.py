"""ข้อ 32 — the 500 coupon with any other makes 11 pairs, and two 200s make 3: 14 of 66.

``check`` lists the pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'counts': (5, 3, 3, 1), 'over': 300}
ANSWER = F(14, 66)
VARIANTS = [{'over': 200}, {'counts': (4, 3, 4, 1)}]
_VALUES = (50, 100, 200, 500)


def solve(counts=(5, 3, 3, 1), over=300):
    good = 0
    for i, a in enumerate(_VALUES):
        for j in range(i, 4):
            if a + _VALUES[j] > over:
                good += comb(counts[i], 2) if i == j else counts[i] * counts[j]
    return F(good, comb(sum(counts), 2))


def check(counts=(5, 3, 3, 1), over=300):
    box = [v for v, c in zip(_VALUES, counts) for _ in range(c)]
    pairs = list(combinations(box, 2))
    return F(sum(a + b > over for a, b in pairs), len(pairs))
