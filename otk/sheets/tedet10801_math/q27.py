"""ข้อ 27 — 2, 6, 3, 1, 4, 7, 5.

``check`` puts the cards in place; p is the place of A."""
from itertools import permutations

PARAMS = {'p': 3}
ANSWER = 3
VARIANTS = [{'p': 2}]


def solve(p=3):
    good = [t for t in permutations(range(1, 8)) if t[4] == 4 and t[0] % 2 == 0 and sum(t[:4]) == sum(t[5:]) and all(abs(a - b) > 1 for a, b in zip(t, t[1:]))]
    assert len(good) == 1
    return good[0][p - 1]


def check(p=3):
    rows = [(a,) for a in (2, 6)]
    for k in range(1, 7):
        rows = [(*t, x) for t in rows for x in range(1, 8) if x not in t and x - t[-1] not in (1, -1) and (x == 4) == (k == 4)]
    good = [t for t in rows if 2 * sum(t[:4]) == 28 - 4]
    return good[0][p - 1] if len(good) == 1 else None

