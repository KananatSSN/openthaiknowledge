"""ข้อ 15 — 10 choices, and 3, 4, 7 makes no triangle.

``check`` tests with Heron's formula; s lists the lengths."""
from itertools import combinations

PARAMS = {'s': (3, 4, 5, 6, 7)}
ANSWER = 9
VARIANTS = [{'s': (2, 4, 5, 6, 7)}]


def solve(s=(3, 4, 5, 6, 7)):
    return sum(a + b > c for a, b, c in combinations(sorted(s), 3))


def check(s=(3, 4, 5, 6, 7)):
    n = 0
    for a in s:
        for b in s:
            for c in s:
                if a < b < c:
                    n += (a + b + c) * (a + b - c) * (a - b + c) * (-a + b + c) > 0
    return n

