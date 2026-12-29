"""ข้อ 27 — g⁴(x) = x and 4 | 2008, so g²⁰⁰⁸(2008) = 2008.

``solve`` reduces the exponent; ``check`` raises the matrix of g to the power modulo common factors."""
from fractions import Fraction
from math import gcd

PARAMS = {'n': 2008}
ANSWER = 2008
VARIANTS = [{'n': 2009}]


def solve(n=2008):
    x = Fraction(2008)
    for _ in range(n % 4):
        x = (x - 5) / (x - 3)
    return x


def check(n=2008):
    p, q = 2008, 1
    for _ in range(n):
        p, q = p - 5 * q, p - 3 * q
        d = gcd(p, q)
        p, q = p // d, q // d
    return Fraction(p, q)
