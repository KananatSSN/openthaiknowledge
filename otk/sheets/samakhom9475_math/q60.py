"""ข้อ 60 — The mean of the ten averages is 10%; five of them are above 10% and four below: only statement 1.

``check`` lists the choices; d is the dividend of company ง."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'d': 22}
ANSWER = '1'
VARIANTS = [{'d': 21}]


def solve(d=22):
    total = 4 + 11 + 9 + d + 4
    # without ง the sums are 24, 19, 17, 24; with ง: d + 15, 13, 8, 20, 15, 13
    above = sum(d + s > 30 for s in (15, 13, 8, 20, 15, 13))
    below = 4 + sum(d + s < 30 for s in (15, 13, 8, 20, 15, 13))
    return ', '.join(k for k, ok in (('1', total == 50), ('2', above == below)) if ok) or 'ไม่มี'


def check(d=22):
    means = [Fraction(sum(c), 3) for c in combinations((4, 11, 9, d, 4), 3)]
    one = sum(means) / len(means) == 10
    two = sum(m > 10 for m in means) == sum(m < 10 for m in means)
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok) or 'ไม่มี'
