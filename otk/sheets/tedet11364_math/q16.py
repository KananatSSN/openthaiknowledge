"""ข้อ 16 — The stars 5, 6 and 7 all give 26.037.

``check`` tries all orders of the cards; d is the 26,037 thousandths."""
from itertools import permutations

PARAMS = {'d': 26037}
ANSWER = 18
VARIANTS = [{'d': 25047}]


def solve(d=26037):
    total = 0
    for s in set(range(1, 10)) - {8, 4, 3}:
        up = sorted((8, 4, 3, s))
        low = int(''.join(map(str, up))) * 10
        high = int(''.join(map(str, up[::-1])))
        if low - high == d:
            total += s
    return total


def check(d=26037):
    ok = 0
    for s in (1, 2, 5, 6, 7, 9):
        n = [1000 * a + 100 * b + 10 * c + e for a, b, c, e in permutations((8, 4, 3, s))]
        ok += s if 10 * min(n) - max(n) == d else 0
    return ok

