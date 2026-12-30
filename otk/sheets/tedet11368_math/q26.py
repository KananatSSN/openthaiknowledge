"""ข้อ 26 — Ten different sums.

``check`` takes three of nine notes; v lists the values."""
from itertools import combinations_with_replacement

PARAMS = {'v': (50, 100, 500)}
ANSWER = 10
VARIANTS = [{'v': (50, 100, 150)}]


def solve(v=(50, 100, 500)):
    return len({sum(t) for t in combinations_with_replacement(v, 3)})


def check(v=(50, 100, 500)):
    a, b, c = v
    return len({a * i + b * j + c * (3 - i - j) for i in range(4) for j in range(4 - i)})

