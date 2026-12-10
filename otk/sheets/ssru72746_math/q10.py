"""ข้อ 10 — ax³ + bx + c of degree 3 in Z₄[x]: a ≠ 0 (3 ways), b and c free (4 each): 48.

The answer is the count. ``check`` lists every (a, b, c) and counts those of degree 3.
"""

from itertools import product

PARAMS = {"n": 4}
ANSWER = 48
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 7}]


def solve(n=4):
    return (n - 1) * n * n


def check(n=4):
    return sum(1 for a, b, c in product(range(n), repeat=3) if a % n != 0)
