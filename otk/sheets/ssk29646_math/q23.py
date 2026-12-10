"""ข้อ 1.23 — the circles touch at M, so AC ∥ BD and AM : BM = AC : BD: y/6 = x/9, x = 1.5y and (x + y) : (x − y) = 5 : 1.

The answer is the ratio. ``check`` uses a homothety centred at M on sample points."""

from fractions import Fraction

PARAMS = {'bd': 9, 'bm': 6}
ANSWER = (5, 1)
VARIANTS = [{'bd': 12}, {'bm': 4}, {'bd': 10, 'bm': 8}]
NOTE = "CD's position does not matter; any line through M gives the same ratio."


def solve(bd=9, bm=6):
    k = Fraction(bd, bm)
    q = (k + 1) / (k - 1)
    return (q.numerator, q.denominator)


def check(bd=9, bm=6):
    import math
    y = 3.0
    s = -y / bm                                      # homothety at M = origin sending B to A
    B = (bm, 0.0)
    D = (bm + bd * math.cos(2.0), bd * math.sin(2.0))
    A, C = (s * B[0], s * B[1]), (s * D[0], s * D[1])
    x = math.dist(A, C)
    q = Fraction((x + y) / (x - y)).limit_denominator(1000)
    return (q.numerator, q.denominator)
