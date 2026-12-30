"""ข้อ 26 — (720 + 360)/4200 = 9/35.

``check`` lists the draws of labelled marbles; w is the number of white marbles among ten."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

PARAMS = {'w': 4}
ANSWER = 44
VARIANTS = [{'w': 5}]


def solve(w=4):
    n = sum(comb(w, k) * comb(10 - w, 4 - k) * comb(w - k, k) * comb(6 - w + k, 3 - k) for k in range(4) if 2 * k <= w and 6 - w + k >= 0)
    p = Fraction(n, comb(10, 4) * comb(6, 3))
    return p.numerator + p.denominator


def check(w=4):
    good = whole = 0
    for t in combinations(range(10), 4):
        rest = [m for m in range(10) if m not in t]
        for s in combinations(rest, 3):
            whole += 1
            good += sum(m < w for m in t) == sum(m < w for m in s)
    g = gcd(good, whole)
    return (good + whole) // g

