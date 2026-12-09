"""ข้อ 11 — the names A, B, C, D go to the 4 males and E, F to the 2 females: 4!·2! = 48 ways.

The answer is the count. ``check`` lists every assignment of the six names to the six puppies and keeps those that respect sex.
"""

from itertools import permutations
from math import factorial

PARAMS = {"m": 4, "f": 2}
ANSWER = 48
VARIANTS = [{"m": 3}, {"f": 3}, {"m": 2, "f": 2}]


def solve(m=4, f=2):
    return factorial(m) * factorial(f)


def check(m=4, f=2):
    names = ["M"] * m + ["F"] * f
    pups = ["M"] * m + ["F"] * f
    return sum(1 for p in permutations(range(m + f)) if all(names[p[i]] == pups[i] for i in range(m + f)))
