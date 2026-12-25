"""ข้อ 32 — there are 19 terms and the cosines of the doubled angles add to 1, so the sums are 9 and 10: 81 + 100 = 181.

The angles go up by ``step`` degrees. ``check`` adds the squares."""
import math
from fractions import Fraction

PARAMS = {'step': 10}
ANSWER = 181
VARIANTS = [{'step': 20}, {'step': 30}, {'step': 15}]


def solve(step):
    n = 180 // step + 1
    r = Fraction(n - 1, n + 1)
    return r.numerator ** 2 + r.denominator ** 2


def check(step):
    angles = [math.radians(d) for d in range(0, 181, step)]
    r = Fraction(sum(math.sin(t) ** 2 for t in angles) / sum(math.cos(t) ** 2 for t in angles)).limit_denominator(500)
    return r.numerator ** 2 + r.denominator ** 2
