"""ข้อ 43 — P(at most one) = 1/5 gives P(both) = 4/5, and 1/3 + 8/15 − 4/5 = 1/15, the key's value.
(The printed numbers contradict each other: P(both) cannot be more than 1/3.)

``check`` solves for the four regions, letting them be negative."""
from fractions import Fraction as F

PARAMS = {'most_one': F(1, 5)}
ANSWER = F(1, 15)
VARIANTS = [{'most_one': F(4, 5)}]


def solve(most_one=F(1, 5)):
    return F(1, 3) + F(8, 15) - (1 - most_one)


def check(most_one=F(1, 5)):
    # both + m = 1/3, both + c = 8/15, both + m + c + none = 1, m + c + none = most_one
    for k in range(-60, 61):
        both = F(k, 60)
        m, c = F(1, 3) - both, F(8, 15) - both
        none = 1 - both - m - c
        if m + c + none == most_one:
            return both + m + c
