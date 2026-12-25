"""ข้อ 2 — (A − B)(A + B) = A − B, and A − B has an inverse, so A + B = I and the determinant is 1.

The printed det(A − B) = 2557 is impossible: for such matrices it is −1, 0 or 1. Only "not 0" is used. ``n`` is the size 5. ``check``
goes through the diagonal 0–1 matrices, to which all such pairs can be brought."""
from itertools import product
from math import prod

PARAMS = {'n': 5}
ANSWER = 1
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 4}]


def solve(n):
    return 1 ** n


def check(n):
    seen = set()
    for a in product((0, 1), repeat=n):
        for b in product((0, 1), repeat=n):
            if prod(x - y for x, y in zip(a, b)):
                seen.add(prod(x + y for x, y in zip(a, b)))
    return seen.pop() if len(seen) == 1 else None
