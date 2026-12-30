"""ข้อ 23 — 7 + 8 + 9 is the only way.

``check`` runs through the three-digit numbers; s is the 24."""
from itertools import combinations

PARAMS = {'s': 24}
ANSWER = 789
VARIANTS = [{'s': 23}]


def solve(s=24):
    best = min((sorted(t) for t in combinations(range(10), 3) if sum(t) == s and 0 not in t))
    return 100 * best[0] + 10 * best[1] + best[2]


def check(s=24):
    return next(v for v in range(100, 1000) if sum(map(int, str(v))) == s and len(set(str(v))) == 3)

