"""ข้อ 5 — 15 2/3 ÷ 1 11/36 = 564/36 ÷ 47/36 = 12 pieces (option 3).

The wire and the piece are (whole, numerator, denominator). The answer is the number of whole pieces. ``check`` cuts piece by piece."""

from fractions import Fraction

PARAMS = {'wire': (15, 2, 3), 'piece': (1, 11, 36)}
ANSWER = 12
VARIANTS = [{'piece': (1, 1, 4)}, {'wire': (20, 1, 2)}, {'wire': (9, 3, 4), 'piece': (0, 5, 8)}]


def solve(wire=(15, 2, 3), piece=(1, 11, 36)):
    w = wire[0] + Fraction(wire[1], wire[2])
    p = piece[0] + Fraction(piece[1], piece[2])
    return int(w // p)


def check(wire=(15, 2, 3), piece=(1, 11, 36)):
    left = wire[0] + Fraction(wire[1], wire[2])
    p = piece[0] + Fraction(piece[1], piece[2])
    n = 0
    while left >= p:
        left -= p
        n += 1
    return n
