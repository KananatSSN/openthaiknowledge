"""ข้อ 41 — 90 rows in all; 30 have the 1s together, 30 the 3s, and 12 both: 90 − 30 − 30 + 12 = 42.

There are two 1s, two 3s and ``twos`` 2s. ``check`` lists the rows."""
from itertools import permutations
from math import factorial

PARAMS = {'twos': 2}
ANSWER = 42
VARIANTS = [{'twos': 1}, {'twos': 3}, {'twos': 4}]


def solve(twos):
    f = factorial
    n = twos + 4
    return f(n) // (4 * f(twos)) - 2 * (f(n - 1) // (2 * f(twos))) + f(n - 2) // f(twos)


def check(twos):
    rows = set(permutations((1, 1) + (2,) * twos + (3, 3)))
    return sum(not any(a == b and a != 2 for a, b in zip(r, r[1:])) for r in rows)
