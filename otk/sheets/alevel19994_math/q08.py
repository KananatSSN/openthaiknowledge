"""ข้อ 8 — x just above −2 gives −2 and x just below 5 gives 4, so A = {−2, …, 4} has 7 members.

``check`` takes the floor of many x."""
import math
from fractions import Fraction

PARAMS = {'lo': -2, 'hi': 5}
ANSWER = 7
VARIANTS = [{'lo': -4}, {'hi': 3}, {'lo': 1, 'hi': 12}]


def solve(lo=-2, hi=5):
    return hi - lo


def check(lo=-2, hi=5):
    return len({math.floor(Fraction(k, 10)) for k in range(10 * lo + 1, 10 * hi)})
