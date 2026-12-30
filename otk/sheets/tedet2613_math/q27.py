"""ข้อ 27 — 985 − 458.

``check`` tries the digits; d is the difference 527."""
from itertools import permutations

PARAMS = {'d': 527}
ANSWER = 4
VARIANTS = [{'d': 627}]


def solve(d=527):
    return next(a for a in range(1, 5) if 985 - (100 * a + 58) == d)


def check(d=527):
    found = []
    for a in (0, 1, 2, 3, 4, 6, 7):
        n = [100 * x + 10 * y + z for x, y, z in permutations((a, 5, 9, 8), 3) if x]
        if max(n) - min(n) == d:
            found.append(a)
    return found[0] if len(found) == 1 else None

