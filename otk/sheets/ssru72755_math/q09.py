"""ข้อ 1.9 — polynomials of degree exactly 2 in Z₃[x]: leading coefficient 2 ways, the others 3 each: 18.

The answer is the count. ``check`` lists coefficient triples and keeps those of degree 2.
"""

from itertools import product

PARAMS = {"n": 3, "d": 2}
ANSWER = 18
VARIANTS = [{"n": 2}, {"n": 5}, {"d": 3}]


def solve(n=3, d=2):
    return (n - 1) * n ** d


def check(n=3, d=2):
    return sum(1 for c in product(range(n), repeat=d + 1) if c[-1] % n)
