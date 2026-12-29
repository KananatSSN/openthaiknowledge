"""ข้อ 42 — Each trip takes any of the 10 boats: 1 − (9 + 25 + 4)/100 = 62/100.

``check`` lists the pairs of trips."""
from itertools import product

PARAMS = {'boats': (3, 5, 2)}
ANSWER = 62 / 100
VARIANTS = [{'boats': (3, 5, 3)}]


def solve(boats=(3, 5, 2)):
    return 1 - sum(b * b for b in boats) / sum(boats) ** 2


def check(boats=(3, 5, 2)):
    kinds = [i for i, b in enumerate(boats) for _ in range(b)]
    v = [a != b for a, b in product(kinds, repeat=2)]
    return sum(v) / len(v)
