"""ข้อ 5 — selling at 20 for 20% profit means a cost of 50/3 a kilogram; 10a + 30b = (50/3)(a + b) gives a : b = 2 : 1.

The answer is (a, b) in lowest terms. ``check`` tries small whole mixtures."""

from fractions import Fraction

PARAMS = {'ca': 10, 'cb': 30, 'price': 20, 'profit': 20}
ANSWER = (2, 1)
VARIANTS = [{'cb': 40}, {'price': 18}, {'ca': 5}]


def solve(ca=10, cb=30, price=20, profit=20):
    c = Fraction(price) / (1 + Fraction(profit, 100))
    r = (cb - c) / (c - ca)
    return (r.numerator, r.denominator)


def check(ca=10, cb=30, price=20, profit=20):
    from math import gcd
    for s in range(2, 101):
        for a in range(1, s):
            b = s - a
            if gcd(a, b) == 1 and (ca * a + cb * b) * (100 + profit) == price * 100 * (a + b):
                return (a, b)
    return None
