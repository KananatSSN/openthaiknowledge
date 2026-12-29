"""ข้อ 33 — 1 − P(all black) − P(all red) = 1 − (4 + 20)/120.

``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'black': 4, 'red': 6, 'n': 3}
ANSWER = 0.8
VARIANTS = [{'black': 5, 'red': 5}, {'red': 3}]


def solve(black=4, red=6, n=3):
    return float(1 - Fraction(comb(black, n) + comb(red, n), comb(black + red, n)))


def check(black=4, red=6, n=3):
    draws = list(combinations('b' * black + 'r' * red, n))
    return sum(len(set(d)) == 2 for d in draws) / len(draws)
