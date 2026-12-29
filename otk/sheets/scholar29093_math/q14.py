"""ข้อ 14 — The heads of each are 0, 1, 2, 3 in 1, 3, 3, 1 of 8 ways: (1 + 27 + 27 + 1)/512 = 7/64.

``check`` lists all throws; n is the number of coins each."""
from itertools import product
from math import comb

PARAMS = {'n': 3}
ANSWER = 7 / 64
VARIANTS = [{'n': 2}]


def solve(n=3):
    return sum(comb(n, k) ** 3 for k in range(n + 1)) / 8 ** n


def check(n=3):
    throws = list(product((0, 1), repeat=3 * n))
    return sum(sum(t[:n]) == sum(t[n:2 * n]) == sum(t[2 * n:]) for t in throws) / len(throws)
