"""ข้อ 11 — 47, 52, 54, 57, 72, 74 and 75.

``check`` counts by the first digit; n is the bound."""
from itertools import permutations

PARAMS = {'n': 45}
ANSWER = 7
VARIANTS = [{'n': 53}]


def solve(n=45):
    return sum(10 * a + b > n for a, b in permutations((2, 4, 5, 7), 2))


def check(n=45):
    total = 0
    for k in range(n + 1, 100):
        a, b = str(k)
        total += a != b and a in '2457' and b in '2457'
    return total

