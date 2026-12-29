"""ข้อ 36 — n(n − 1) = 1,722 = 42 · 41, so there are 42 students.

``check`` counts up."""
import math

PARAMS = {'cards': 1722}
ANSWER = 42
VARIANTS = [{'cards': 870}, {'cards': 1260}, {'cards': 2450}]


def solve(cards=1722):
    return (1 + math.isqrt(1 + 4 * cards)) // 2


def check(cards=1722):
    n = 1
    while sum(n - 1 for _ in range(n)) < cards:
        n += 1
    assert n * (n - 1) == cards
    return n
