"""ข้อ 5 — Sets of digits with a sum divisible by 3: {0, 2, 4}, {0, 4, 8} give 4 numbers each and {2, 4, 6}, {4, 6, 8} six each: 20.

``check`` tests every number; d is the divisor."""
from itertools import combinations

PARAMS = {'d': 6}
ANSWER = 20
VARIANTS = [{'d': 18}]


def solve(d=6):
    return sum(4 if 0 in s else 6 for s in combinations((0, 2, 4, 6, 8), 3) if sum(s) % (d // 2) == 0)


def check(d=6):
    return sum(n % d == 0 and set(str(n)) <= set('02468') and len(set(str(n))) == 3 for n in range(100, 1000))
