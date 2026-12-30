"""ข้อ 23 — 1, 3, 7 and 9 are the units digits.

``check`` builds the primes; c lists the cards."""
from itertools import permutations

PARAMS = {'c': (1, 2, 3, 4, 5, 6, 7, 9)}
ANSWER = 190
VARIANTS = [{'c': (1, 3, 4, 5, 6, 7, 8, 9)}]


def solve(c=(1, 2, 3, 4, 5, 6, 7, 9)):
    units = (1, 3, 7, 9)
    tens = list(c)
    for u in units:
        tens.remove(u)
    return 10 * sum(tens) + sum(units)


def check(c=(1, 2, 3, 4, 5, 6, 7, 9)):
    sums = set()
    for p in permutations(c):
        n = [10 * p[k] + p[k + 1] for k in range(0, 8, 2)]
        if n[0] <= n[1] <= n[2] <= n[3] and all(x % d for x in n for d in (2, 3, 5, 7) if x != d):
            sums.add(sum(n))
    assert len(sums) == 1
    return sums.pop()

