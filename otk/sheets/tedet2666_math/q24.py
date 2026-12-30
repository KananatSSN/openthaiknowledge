"""ข้อ 24 — A, C, E stand on a slanting line, so B is in column 2 or 5.

``check`` tries all places; d is the column of D."""
from itertools import permutations

PARAMS = {'d': 1}
ANSWER = 7
VARIANTS = [{'d': 5}]


def solve(d=1):
    free = [c for c in range(1, 6) if c != d]
    return sum(b for b in free if any({a, a + 1, a + 2} | {b} == set(free) for a in free))


def check(d=1):
    found = set()
    for cols in permutations(range(1, 6)):
        a, b, c, dd, e = cols
        if dd == d:
            for ra, rc, re in permutations((2, 3, 4)):
                touch = abs(rc - re) == abs(c - e) == 1 and abs(rc - ra) == abs(c - a) == 1
                if touch and a < c:
                    found.add(b)
    return sum(found)

