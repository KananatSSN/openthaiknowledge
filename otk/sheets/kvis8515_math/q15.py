"""ข้อ II.7 — colour sequences of 10 draws (two colours) with fewer than 3 changes: choose the first colour and the change positions among
9 gaps, 2(C(9, 0) + C(9, 1) + C(9, 2)) = 92.

The answer is the count. ``check`` lists all 2¹⁰ sequences.
"""

from itertools import product
from math import comb

PARAMS = {"n": 10, "t": 3}
ANSWER = 92
VARIANTS = [{"t": 1}, {"n": 6}, {"n": 12, "t": 5}]


def solve(n=10, t=3):
    return 2 * sum(comb(n - 1, c) for c in range(t))


def check(n=10, t=3):
    return sum(1 for s in product("GP", repeat=n) if sum(a != b for a, b in zip(s, s[1:])) < t)
