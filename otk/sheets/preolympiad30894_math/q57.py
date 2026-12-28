"""ข้อ 57 — Even + even 2·2, odd + odd 3·3: 13 of 25 pairs.

``check`` lists the pairs."""
from fractions import Fraction

PARAMS = {'red': (2, 3, 8, 11, 15), 'blue': (1, 5, 7, 10, 12)}
ANSWER = Fraction(13, 25)
VARIANTS = [{'red': (2, 4, 6, 7)}, {'blue': (1, 3, 5)}, {'red': (1, 2), 'blue': (3, 4, 6, 9)}]


def solve(red=(2, 3, 8, 11, 15), blue=(1, 5, 7, 10, 12)):
    r, b = sum(n % 2 for n in red), sum(n % 2 for n in blue)
    return Fraction(r * b + (len(red) - r) * (len(blue) - b), len(red) * len(blue))


def check(red=(2, 3, 8, 11, 15), blue=(1, 5, 7, 10, 12)):
    return Fraction(sum((x + y) % 2 == 0 for x in red for y in blue), len(red) * len(blue))
