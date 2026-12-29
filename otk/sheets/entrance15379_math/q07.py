"""ข้อ 7 — 5 + 4 − 1 = 8 of the numbers will do, C(8, 2).

``check`` lists the pairs."""
from itertools import combinations
from math import comb

PARAMS = {'n': 20, 'p': 4, 'q': 5}
ANSWER = 28
VARIANTS = [{'n': 25}, {'q': 7}]


def solve(n=20, p=4, q=5):
    return comb(n // p + n // q - n // (p * q), 2)


def check(n=20, p=4, q=5):
    return sum((a % p == 0 or a % q == 0) and (b % p == 0 or b % q == 0) for a, b in combinations(range(1, n + 1), 2))
