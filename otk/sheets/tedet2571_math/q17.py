"""ข้อ 17 — The votes for and against differ by 4%, which is 30.

``check`` tries every total; d is the 30 ballots."""
from fractions import Fraction

PARAMS = {'d': 30}
ANSWER = 390
VARIANTS = [{'d': 24}]


def solve(d=30):
    return Fraction(52 * d, 52 - 48)


def check(d=30):
    return next(y for y in range(d, 5000) if 100 * (y - d) == 48 * (2 * y - d))

