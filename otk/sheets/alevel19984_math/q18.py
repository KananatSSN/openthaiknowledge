"""ข้อ 18 — Red has probability 1/5 each time, so three reds in five draws: 10(1/5)³(4/5)².

``check`` lists every run of draws from the five balls."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'draws': 5, 'red': 3}
ANSWER = 10 * Fraction(1, 5) ** 3 * Fraction(4, 5) ** 2
VARIANTS = [{'red': 2}, {'draws': 4}, {'draws': 6, 'red': 1}]


def solve(draws=5, red=3):
    return comb(draws, red) * Fraction(1, 5) ** red * Fraction(4, 5) ** (draws - red)


def check(draws=5, red=3):
    runs = list(product(range(5), repeat=draws))               # ball 0 is red
    return Fraction(sum(run.count(0) == red for run in runs), len(runs))
