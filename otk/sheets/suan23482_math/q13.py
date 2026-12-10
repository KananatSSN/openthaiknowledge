"""ข้อ 13 — between the parallels the zig-zag at the inner corner gives x = 28 + 44 = 72°; on the other side, 90 = (180 − 142) +
(180 − y) gives y = 128°: x : y = 9 : 16.

The answer is x : y. The figure is read as the transcript describes it. ``check`` sums the hexagon's angles in another order."""

from fractions import Fraction

PARAMS = {'a': 142, 'b': 28, 'd': 44, 'q': 90}
ANSWER = (9, 16)
VARIANTS = [{'b': 32}, {'a': 130}, {'d': 52, 'q': 100}]
NOTE = 'The figure is read as the transcript describes it.'


def solve(a=142, b=28, d=44, q=90):
    x = b + d
    y = 180 + (180 - a) - q
    qr = Fraction(x, y)
    return (qr.numerator, qr.denominator)


def check(a=142, b=28, d=44, q=90):
    # the six angles of a non-convex hexagon with one reflex corner (360 − x) add to 720
    x = b + d
    y = 720 - (a + b + (360 - x) + d + q)
    qr = Fraction(x, y)
    return (qr.numerator, qr.denominator)
