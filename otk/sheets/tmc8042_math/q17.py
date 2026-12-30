"""ข้อ 17 — arcsin grows faster than arctan on both sides of 0, so x = 0 is the only solution.

``check`` counts zeros and sign changes on [−1, 1]; k is a factor in front of arctan x."""
from math import asin, atan

PARAMS = {'k': 1}
ANSWER = 1
VARIANTS = [{'k': 1.5}]


def solve(k=1):
    # for 1 < k < 2 the curve k·arctan x starts above and ends below: one more solution on each side
    return 1 if k <= 1 else 3


def check(k=1):
    xs = [j / 1000 for j in range(-1000, 1001)]
    d = [asin(x) - k * atan(x) for x in xs]
    return sum(v == 0 for v in d) + sum(a * b < 0 for a, b in zip(d, d[1:]))
