"""ข้อ 25 — The order is B, E, F, D, A, C.

``check`` builds the order from the place of A; g is the number of places between B and F."""
from itertools import permutations

PARAMS = {'g': 2}
ANSWER = 623
VARIANTS = [{'g': 4}]


def solve(g=2):
    found = set()
    for a, b, c, d, e, f in permutations(range(1, 7)):
        if d == a - 1 and e not in (1, 6) and f == b + g and c % 2 == 0 and a % 2:
            found.add(100 * c + 10 * e + f)
    assert len(found) == 1
    return found.pop()


def check(g=2):
    found = set()
    for a in (3, 5):
        free = {1, 2, 3, 4, 5, 6} - {a, a - 1}
        for c in free & {2, 4, 6}:
            for b in free - {c}:
                if b + g in free - {c}:
                    e, = free - {c, b, b + g}
                    if 1 < e < 6:
                        found.add((c, e, b + g))
    return int(''.join(map(str, found.pop()))) if len(found) == 1 else None

