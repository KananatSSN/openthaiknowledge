"""ข้อ 45 — C(5, 3)·C(5, 2) = 100 groups, each in 3!·3! = 36 orders: 3,600. (The key has 1,200.)

``check`` lists the queues of five."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'men': 3}
ANSWER = 3600
VARIANTS = [{'men': 2}]


def solve(men=3):
    w = 5 - men
    return comb(5, men) * comb(5, w) * factorial(w + 1) * factorial(men)


def check(men=3):
    n = 0
    for q in permutations(range(10), 5):
        at = [i for i, p in enumerate(q) if p < 5]
        n += len(at) == men and at[-1] - at[0] == men - 1
    return n
