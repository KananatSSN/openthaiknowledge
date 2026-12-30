"""ข้อ 25 — The sizes give 2^(k/2) = 2ᵏ, so only k = 0 fits.

``check`` follows ((1 − i)/2)ᵏ exactly in both directions; c is a factor in front of 2ᵏ."""
from fractions import Fraction
from math import log2

PARAMS = {'c': 1}
ANSWER = 1
VARIANTS = [{'c': 3}]


def solve(c=1):
    # (1 + i)^(−k) = c needs |c| = 2^(−k/2) and an argument that is a multiple of 2π
    k = -2 * log2(c)
    return int(k == int(k) and k % 8 == 0)


def check(c=1):
    count = int(c == 1)
    for x, y in ((Fraction(1, 2), Fraction(-1, 2)), (Fraction(1), Fraction(1))):      # (1 − i)/2 and its inverse
        a, b = Fraction(1), Fraction(0)
        for _ in range(200):
            a, b = a * x - b * y, a * y + b * x
            count += (a, b) == (c, 0)
    return count
