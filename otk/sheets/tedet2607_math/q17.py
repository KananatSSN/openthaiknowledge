"""ข้อ 17 — One or two tails: (4 + 6)/16 = 5/8.

``check`` lists the throws; n is the number of coins."""
from fractions import Fraction
from itertools import product
from math import comb, gcd

PARAMS = {'n': 4}
ANSWER = 13
VARIANTS = [{'n': 6}]


def solve(n=4):
    p = Fraction(sum(comb(n, k) for k in range(1, n // 2 + 1)), 2 ** n)
    return p.numerator + p.denominator


def check(n=4):
    good = sum(1 <= sum(t) <= n - sum(t) for t in product((0, 1), repeat=n))
    k = gcd(good, 2 ** n)
    return (good + 2 ** n) // k

