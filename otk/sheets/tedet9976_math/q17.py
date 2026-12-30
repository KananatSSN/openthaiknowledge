"""ข้อ 17 — The sum is 63/64.

``check`` adds in parts of the smallest fraction; n is the number of parts."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 64
VARIANTS = [{'n': 5}]


def solve(n=6):
    rest = 1 - sum(Fraction(1, 2 ** k) for k in range(1, n + 1))
    assert rest.numerator == 1
    return rest.denominator


def check(n=6):
    whole = 2 ** n
    parts, piece = 0, whole
    for _ in range(n):
        piece //= 2
        parts += piece
    return whole // (whole - parts)

