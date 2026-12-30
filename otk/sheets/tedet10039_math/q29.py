"""ข้อ 29 — 7, 3, 2, 5, 9, 8, 4, 6, 1.

``check`` builds the row with 7 and 1 at the ends; s lists the four sums."""
from itertools import accumulate, permutations

PARAMS = {'s': (28, 16, 38, 45)}
ANSWER = 42
VARIANTS = [{'s': (6, 37, 13, 45)}]


def solve(s=(28, 16, 38, 45)):
    between = lambda p, a, b: sum(p[min(p.index(a), p.index(b)):max(p.index(a), p.index(b)) + 1])
    found = set()
    # the last sum is 45, so 7 and 1 are at the ends
    for m in permutations((2, 3, 4, 5, 6, 8, 9)):
        for p in ((7, *m, 1), (1, *m, 7)):
            if p[0] > p[8] and all(between(p, a, b) == t for (a, b), t in zip(((2, 4), (2, 9), (7, 4), (7, 1)), s)):
                found.add(p[0] * p[1] * p[2])
    assert len(found) == 1
    return found.pop()


def check(s=(28, 16, 38, 45)):
    found = set()


    def grow(row, left):
        # running totals up to and including each digit
        total = dict(zip(row, accumulate(row)))
        pairs = ((2, 4), (2, 9), (7, 4), (7, 1))
        for (a, b), t in zip(pairs, s):
            if a in total and b in total and abs(total[a] - total[b]) + (a if total[a] < total[b] else b) != t:
                return
        if not left:
            if row[0] > row[-1]:
                found.add(row[0] * row[1] * row[2])
            return
        for d in sorted(left):
            grow([*row, d], left - {d})


    for first in range(2, 10):
        grow([first], set(range(1, 10)) - {first})
    return found.pop() if len(found) == 1 else None

