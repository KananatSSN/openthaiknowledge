"""ข้อ 35 — The other seven letters differ: C(7, 3) · 6!/3! = 35 · 120 = 4200.

``check`` lists the different words; k is the number of A's wanted."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'k': 3}
ANSWER = 4200
VARIANTS = [{'k': 2}]


def solve(k=3):
    return comb(7, 6 - k) * factorial(6) // factorial(k)


def check(k=3):
    return sum(w.count('A') == k for w in set(permutations('SUWANTHADA', 6)))
