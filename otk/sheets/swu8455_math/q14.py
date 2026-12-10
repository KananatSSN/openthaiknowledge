"""ข้อ 14 — with d = 42: the corners outside the circle are 1764 − 1386 = 378 = 3/14 of the square; the perimeters differ by 168 − 132 =
36; the radius is half the side; but the arc AB is a quarter circle, 33 yards, so half of it is 16.5 (statement 3 is false).

The answer is the false statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'d': 42}
ANSWER = 3
VARIANTS = [{'d': 28}, {'d': 84}, {'d': 14}]
NOTE = 'Variants change the diameter, so other statements can fail too.'


def solve(d=42):
    pi = Fraction(22, 7)
    r = Fraction(d, 2)
    sq, ci = d * d, pi * r * r
    sts = [(sq - ci) / sq == Fraction(3, 14), 4 * d - pi * d == 36, pi * d / 4 / 2 == 33, r == Fraction(d, 2)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(d=42):
    pi = 22 / 7
    r = d / 2
    close = lambda a, b: abs(a - b) < 1e-9
    sts = [close((d * d - pi * r * r) / (d * d), 3 / 14), close(4 * d - 2 * pi * r, 36), close(2 * pi * r / 8, 33), close(r, d / 2)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
