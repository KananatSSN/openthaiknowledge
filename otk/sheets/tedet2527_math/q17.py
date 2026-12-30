"""ข้อ 17 — The denominators 24, 25, 26 and 27.

``check`` tests the fractions; m is the 19."""
from fractions import Fraction
from math import gcd

PARAMS = {'m': 19}
ANSWER = 4
VARIANTS = [{'m': 20}]


def solve(m=19):
    low, high = Fraction(11 * m, 9), Fraction(13 * m, 9)
    return sum(low < d < high and gcd(m, d) == 1 for d in range(1, 10 * m))


def check(m=19):
    ok = set()
    for d in range(1, 10 * m):
        v = Fraction(m, d)
        if v.numerator == m and Fraction(9, 13) < v < Fraction(9, 11):
            ok.add(v)
    return len(ok)

