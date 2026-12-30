"""ข้อ 19 — The three digits differ and none is 0.

``check`` builds the numbers from the doubled pairs; m is the factor 2."""
from itertools import combinations

PARAMS = {'m': 2}
ANSWER = 22
VARIANTS = [{'m': 3}]


def solve(m=2):
    return sum(a * b * c % 10 != 0 and any(x == m * y for x, y in ((a, b), (a, c), (b, c))) for a, b, c in combinations(range(9, -1, -1), 3))


def check(m=2):
    found = set()
    for low in range(1, 10):
        for third in range(1, 10):
            digits = {low, m * low, third}
            if m * low < 10 and len(digits) == 3 and not (5 in digits and digits & {2, 4, 6, 8}):
                found.add(tuple(sorted(digits)))
    return len(found)

