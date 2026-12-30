"""ข้อ 8 — 5/6 of the work in half an hour.

``check`` tries the number of robots; t is the time in minutes."""
from fractions import Fraction

PARAMS = {'t': 30}
ANSWER = 10
VARIANTS = [{'t': 20}]


def solve(t=30):
    return Fraction(5, 6) / (Fraction(1, 6) * Fraction(t, 60))


def check(t=30):
    # one robot does 1/360 of the work in a minute; 300 parts are left
    return next(n for n in range(1, 400) if n * t == 300)

