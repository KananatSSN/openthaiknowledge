"""ข้อ 25 — The product is (n + 1)/3 > 2554, so n + 1 > 7662 and the smallest n is 7662.

``check`` multiplies the factors; limit is the 2554."""
from fractions import Fraction

PARAMS = {'limit': 2554}
ANSWER = 7662
VARIANTS = [{'limit': 100}]


def solve(limit=2554):
    return 3 * limit


def check(limit=2554):
    n, p = 3, Fraction(4, 3)
    while p <= limit:
        n += 1
        p *= 1 + Fraction(1, n)
    return n

