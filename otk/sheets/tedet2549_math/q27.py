"""ข้อ 27 — 4!(1 − 1 + 1/2 − 1/6 + 1/24).

``check`` lists all ways out; n is the 4 cars."""
from itertools import permutations

PARAMS = {'n': 4}
ANSWER = 9
VARIANTS = [{'n': 5}]


def solve(n=4):
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return b


def check(n=4):
    return sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))

