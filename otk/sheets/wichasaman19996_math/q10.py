"""ข้อ 10 — 4 of the 220 employees are 60 or older, so P(under 60) = 216/220 = 54/55.

The answer is the share of the table below the last class. ``check`` adds the younger classes."""

from fractions import Fraction

PARAMS = {'counts': (42, 96, 38, 40, 4)}
ANSWER = Fraction(54, 55)
VARIANTS = [{'counts': (10, 20, 30, 40, 50)}, {'counts': (5, 5, 5, 5)}, {'counts': (12, 30, 8)}]


def solve(counts=(42, 96, 38, 40, 4)):
    return 1 - Fraction(counts[-1], sum(counts))


def check(counts=(42, 96, 38, 40, 4)):
    return Fraction(sum(counts[:-1]), sum(counts))
