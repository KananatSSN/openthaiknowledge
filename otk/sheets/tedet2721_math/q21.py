"""ข้อ 21 — 1356 ÷ 120 = 11.3 and 0.6 more. The answer is the option number.

``check`` takes the mean of the daily means; o lists ten times the options."""
from fractions import Fraction

PARAMS = {'o': (103, 112, 119, 121, 130)}
ANSWER = 3
VARIANTS = [{'o': (103, 112, 121, 119, 130)}]


def solve(o=(103, 112, 119, 121, 130)):
    return o.index((363 + 351 + 333 + 309) * 10 // 120 + 6) + 1


def check(o=(103, 112, 119, 121, 130)):
    daily = sum(Fraction(x, 30) for x in (363, 351, 333, 309)) / 4 + Fraction(3, 5)
    return next(k for k, x in enumerate(o, 1) if Fraction(x, 10) == daily)

