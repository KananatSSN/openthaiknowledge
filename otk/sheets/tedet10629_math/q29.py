"""ข้อ 29 — 144 points in six general rounds: 4 · 30 + 2 · 12.

``check`` adds round by round; s is the sum."""
from itertools import combinations_with_replacement

PARAMS = {'s': 264}
ANSWER = 4
VARIANTS = [{'s': 234}]


def solve(s=264):
    good = {a for a in range(7) for t in combinations_with_replacement((12, 9, 7, 6, 5, 4, 3, 2, 1), 6 - a) if 2 * 60 + 30 * a + sum(t) == s}
    assert len(good) == 1
    return good.pop()


def check(s=264):
    states = {(120, 0)}
    for _ in range(6):
        states = {(p + x, f + (x == 30)) for p, f in states for x in (30, 12, 9, 7, 6, 5, 4, 3, 2, 1)}
    first = [f for p, f in states if p == s]
    return first[0] if len(first) == 1 else None

