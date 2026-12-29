"""ข้อ 33 — both subjects are passed with chance 2/15, so at least one with 2/5 + 1/3 − 2/15.

``check`` shares 15 students out over the four cases."""
from fractions import Fraction as F

PARAMS = {'most': F(13, 15)}
ANSWER = 0.6
VARIANTS = [{'most': F(14, 15)}, {'most': F(12, 15)}]


def solve(most=F(13, 15)):
    return F(2, 5) + F(1, 3) - (1 - most)


def check(most=F(13, 15)):
    for both in range(16):
        maths, english = 6 - both, 5 - both
        none = 15 - both - maths - english
        if min(maths, english, none) >= 0 and F(none + maths + english, 15) == most:
            return F(both + maths + english, 15)
