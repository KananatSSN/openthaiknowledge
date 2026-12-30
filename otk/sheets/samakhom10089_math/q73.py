"""ข้อ 73 — Two of {1, 2, 3}, one of {7, …, 10} and one of {4, 5, 6}: 3 · 4 · 3/210 = 6/35.

``check`` lists the draws; N is the number of tickets."""
from itertools import combinations
from math import comb

PARAMS = {'N': 10}
ANSWER = 6 / 35
VARIANTS = [{'N': 9}]


def solve(N=10):
    return 3 * (N - 6) * 3 / comb(N, 4)


def check(N=10):
    draws = list(combinations(range(1, N + 1), 4))
    return sum(sum(x < 4 for x in d) == 2 and sum(x > 6 for x in d) == 1 for d in draws) / len(draws)
