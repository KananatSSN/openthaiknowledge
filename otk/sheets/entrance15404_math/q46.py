"""ข้อ 46 — 8 comes in 5 ways and 7 in 6, so 36 − 11 = 25.

``check`` lists the throws."""
from itertools import product

PARAMS = {'wins': (8, 7)}
ANSWER = 25
VARIANTS = [{'wins': (9, 6)}]


def solve(wins=(8, 7)):
    return 36 - sum(6 - abs(7 - w) for w in wins)


def check(wins=(8, 7)):
    return sum(a + b not in wins for a, b in product(range(1, 7), repeat=2))
