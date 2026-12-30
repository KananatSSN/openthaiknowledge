"""ข้อ 20 — Half of half of the 24 orders.

``check`` lists the orders; n is the number of cards 4."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 4}
ANSWER = 6
VARIANTS = [{'n': 5}]


def solve(n=4):
    return factorial(n) // factorial(n - 4) // 4


def check(n=4):
    return sum(c > a and d > b for a, b, c, d in permutations(range(1, n + 1), 4))

