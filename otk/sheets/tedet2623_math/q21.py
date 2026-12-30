"""ข้อ 21 — 610, 601, 511, 502, 111 and 102.

``check`` tries the numbers of cards of each kind; c lists the cards."""
from itertools import combinations

PARAMS = {'c': (500, 100, 10, 1, 1)}
ANSWER = 6
VARIANTS = [{'c': (500, 100, 10, 5, 1)}]


def solve(c=(500, 100, 10, 1, 1)):
    return len({a + b + d for a, b, d in combinations(c, 3) if a + b + d > 99})


def check(c=(500, 100, 10, 1, 1)):
    sums = set()
    for m in range(2 ** len(c)):
        pick = [v for k, v in enumerate(c) if m >> k & 1]
        if len(pick) == 3 and len(str(sum(pick))) == 3:
            sums.add(sum(pick))
    return len(sums)

