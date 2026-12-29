"""ข้อ 30 — together at the table of four: C(5, 2)·3!·2! = 120; at the table of three: C(5, 1)·3!·2! = 60; 180 in all.

``check`` seats everyone and counts arrangements up to turning each table."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'a': 4, 'b': 3}
ANSWER = 180
VARIANTS = [{'a': 3, 'b': 3}, {'a': 5, 'b': 2}]


def solve(a=4, b=3):
    n = a + b
    return (comb(n - 2, a - 2) + comb(n - 2, b - 2)) * factorial(a - 1) * factorial(b - 1)


def check(a=4, b=3):
    count = sum((0 in row[:a]) == (1 in row[:a]) for row in permutations(range(a + b)))
    return count // (a * b)             # each arrangement appears once for every turn of both tables
