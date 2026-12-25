"""ข้อ 16 — of the 20 rows, turning by 0 fixes 20, by 2 or 4 places fixes 2 each, by the others none: (20 + 2 + 2)/6 = 4.

Rotations are the same arrangement, reflections are not. ``check`` groups the rows by rotation."""
from itertools import combinations
from math import comb, gcd

PARAMS = {'white': 3, 'red': 3}
ANSWER = 4
VARIANTS = [{'white': 2}, {'white': 4, 'red': 4}, {'white': 2, 'red': 6}]


def solve(white, red):
    n = white + red
    total = 0
    for turn in range(n):
        cycles = gcd(turn, n)
        size = n // cycles
        if white % size == 0:
            total += comb(cycles, white // size)
    return total // n


def check(white, red):
    n = white + red
    rows = [tuple(int(i in s) for i in range(n)) for s in combinations(range(n), white)]
    return len({min(r[k:] + r[:k] for k in range(n)) for r in rows})
