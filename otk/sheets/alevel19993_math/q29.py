"""ข้อ 29 — The sums 1,850 + 4,000 lose 20 + 40, so the mean is 5,790/30 = 193 baht.

``check`` corrects the two group means first."""
from fractions import Fraction

PARAMS = {'girls': (10, 185), 'boys': (20, 200), 'extra': (20, 40)}
ANSWER = 193
VARIANTS = [{'extra': (50, 10)}, {'girls': (15, 180)}, {'boys': (30, 210), 'extra': (30, 90)}]


def solve(girls=(10, 185), boys=(20, 200), extra=(20, 40)):
    return Fraction(girls[0] * girls[1] + boys[0] * boys[1] - sum(extra), girls[0] + boys[0])


def check(girls=(10, 185), boys=(20, 200), extra=(20, 40)):
    n = girls[0] + boys[0]
    g, b = girls[1] - Fraction(extra[0], girls[0]), boys[1] - Fraction(extra[1], boys[0])
    return g * Fraction(girls[0], n) + b * Fraction(boys[0], n)
