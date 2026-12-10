"""ข้อ 25 — three different digits making a multiple of 5: ending in 0, 9·8 = 72; ending in 5, 8·8 = 64: 136.

The answer is the count. ``check`` lists every arrangement."""

PARAMS = {'d': 5, 'length': 3}
ANSWER = 136
VARIANTS = [{'d': 2}, {'length': 4}, {'d': 10}]


def solve(d=5, length=3):
    from math import perm
    ends = [e for e in range(10) if e % d == 0 and (d == 10 or e < 10)] if d != 10 else [0]
    total = 0
    for e in ends:
        if e == 0:
            total += perm(9, length - 1)
        else:
            total += 8 * perm(8, length - 2)
    return total


def check(d=5, length=3):
    from itertools import permutations
    return sum(1 for t in permutations(range(10), length) if t[0] != 0 and int("".join(map(str, t))) % d == 0)
