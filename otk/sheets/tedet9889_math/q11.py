"""ข้อ 11 — The ant is back after 6 of 27 walks: 2/9. The answer is the pair (numerator, denominator).

``check`` lists the walks; n is the number of steps."""
from fractions import Fraction
from itertools import product
from math import gcd

PARAMS = {'n': 3}
ANSWER = (2, 9)
VARIANTS = [{'n': 4}]


def solve(n=3):
    p = Fraction(1)
    for _ in range(n):
        p = (1 - p) / 3
    return (p.numerator, p.denominator)


def check(n=3):
    good = whole = 0
    for w in product(range(4), repeat=n):
        way = (0,) + w
        if all(a != b for a, b in zip(way, way[1:])):
            whole += 1
            good += w[-1] == 0
    g = gcd(good, whole)
    return (good // g, whole // g)

