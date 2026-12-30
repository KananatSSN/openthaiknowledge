"""ข้อ 25 — 25/32 + 2/21 = 589/672 in lowest terms, and 589 + 672 = 1261.

``check`` adds with whole numbers and divides by common factors; q is the 21, with q − 1 above it."""
from fractions import Fraction

PARAMS = {'q': 21}
ANSWER = 1261
VARIANTS = [{'q': 32}]


def solve(q=21):
    v = Fraction(25, 32) + Fraction(2, q)
    return v.numerator + v.denominator


def check(q=21):
    # f(25/64) = 2 · 25/64 because 25 ≤ 32; f((q − 1)/q) = 2(q − (q − 1))/q
    top, low = 2 * 25 * q + 2 * (q - (q - 1)) * 64, 64 * q
    for d in range(2, 200):
        while top % d == 0 and low % d == 0:
            top, low = top // d, low // d
    return top + low
