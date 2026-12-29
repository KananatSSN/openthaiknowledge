"""ข้อ 1 — Onto maps of a finite set to itself are permutations; those with no fixed point number 9.

``check`` lists the permutations."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 4}
ANSWER = 9
VARIANTS = [{'n': 5}]


def solve(n=4):
    return sum((-1) ** k * factorial(n) // factorial(k) for k in range(n + 1))


def check(n=4):
    return sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))
