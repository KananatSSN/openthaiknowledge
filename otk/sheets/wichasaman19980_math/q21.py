"""ข้อ 21 — P(even product) = 1 − C(5, 2)/C(9, 2) = 13/18, so the mean gain is 180·13/18 − 90 = 40 baht.

A positive answer is a profit per game. ``check`` averages over every pair of tickets."""
import math
from fractions import Fraction
from itertools import combinations

PARAMS = {'n': 9, 'fee': 90, 'prize': 180}
ANSWER = 40
VARIANTS = [{'n': 7}, {'prize': 108}, {'n': 10, 'fee': 70}]


def solve(n=9, fee=90, prize=180):
    p = 1 - Fraction(math.comb((n + 1) // 2, 2), math.comb(n, 2))
    return p * prize - fee


def check(n=9, fee=90, prize=180):
    gains = [(prize if a * b % 2 == 0 else 0) - fee for a, b in combinations(range(1, n + 1), 2)]
    return Fraction(sum(gains), len(gains))
