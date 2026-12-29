"""ข้อ 32 — the three roses are all together in 3! · 4! of the 6! rows, a chance of 1/5, so 4/5 otherwise.

As printed, "no roses side by side at all" has the chance 1/5, which is not an option; every option is above 3/4, so the
question is read as "the roses are not all together".
``check`` lists the rows."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial

PARAMS = {'roses': 3, 'others': 3}
ANSWER = 0.8
VARIANTS = [{'others': 4}, {'roses': 2}]


def solve(roses=3, others=3):
    return 1 - F(factorial(roses) * factorial(others + 1), factorial(roses + others))


def check(roses=3, others=3):
    good = total = 0
    for row in permutations(range(roses + others)):
        spots = [i for i, v in enumerate(row) if v < roses]
        total += 1
        good += spots[-1] - spots[0] != roses - 1
    return F(good, total)
