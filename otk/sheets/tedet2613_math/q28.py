"""ข้อ 28 — No two marks are 10 apart. The answer is the option number.

``check`` lays the lengths at every mark; m lists the marks."""
from itertools import combinations

PARAMS = {'m': (0, 3, 4, 9, 11), 'o': (2, 5, 7, 8, 10)}
ANSWER = 5
VARIANTS = [{'m': (0, 3, 4, 10, 12), 'o': (2, 6, 7, 5, 10)}]


def solve(m=(0, 3, 4, 9, 11), o=(2, 5, 7, 8, 10)):
    gaps = {b - a for a, b in combinations(m, 2)}
    bad = [k for k, v in enumerate(o, 1) if v not in gaps]
    return bad[0] if len(bad) == 1 else None


def check(m=(0, 3, 4, 9, 11), o=(2, 5, 7, 8, 10)):
    return [any(a + v in m for a in m) for v in o].index(False) + 1

