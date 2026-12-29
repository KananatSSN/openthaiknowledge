"""ข้อ 36 — ∅ is an identity and X∗X = ∅, so 1, 2 and 4 hold; no single X has X∗Y = ∅ for every Y, so 3 is false.

``solve`` tests a set of 3 members bit by bit, ``check`` one of 2 members with sets; the variant puts union for ∗."""
from itertools import combinations

PARAMS = {'op': 'difference'}
ANSWER = '3'
VARIANTS = [{'op': 'union'}]


def solve(op='difference'):
    U = range(8)

    def star(x, y):
        return x ^ y if op == 'difference' else x | y
    truth = (any(all(star(x, y) == star(y, x) == y for y in U) for x in U),
             all(any(star(x, y) == star(y, x) == y for x in U) for y in U),
             any(all(star(x, y) == star(y, x) == 0 for y in U) for x in U),
             all(any(star(x, y) == star(y, x) == 0 for x in U) for y in U))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)


def check(op='difference'):
    U = [frozenset(c) for k in range(3) for c in combinations((1, 2), k)]
    keep, vanish = {}, {}
    for x in U:
        for y in U:
            z = (x - y) | (y - x) if op == 'difference' else x | y
            keep[x, y], vanish[x, y] = z == y, not z
    false = []
    for i, table in ((1, keep), (3, vanish)):
        if not any(all(table[x, y] for y in U) for x in U):
            false.append(i)
        if not all(any(table[x, y] for x in U) for y in U):
            false.append(i + 1)
    return ', '.join(map(str, sorted(false)))
