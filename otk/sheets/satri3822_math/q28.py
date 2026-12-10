"""ข้อ 28 — seven days averaging 150 make 1050; the six recorded days add to 901, so Wednesday had 149.

The answer is Wednesday's eggs. ``check`` tries every count."""

from fractions import Fraction

PARAMS = {'known': (153, 149, 154, 151, 142, 152), 'mean': 150}
ANSWER = 149
VARIANTS = [{'mean': 151}, {'known': (153, 149, 154, 151, 142, 160)}, {'mean': 148}]


def solve(known=(153, 149, 154, 151, 142, 152), mean=150):
    return mean * 7 - sum(known)


def check(known=(153, 149, 154, 151, 142, 152), mean=150):
    return next(w for w in range(0, 2000) if Fraction(sum(known) + w, 7) == mean)
