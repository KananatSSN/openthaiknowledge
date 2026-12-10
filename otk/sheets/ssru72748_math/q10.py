"""ข้อ 10 — polynomials of degree at most 2 in Z₄[x]: a + bx + cx², not all zero (the zero polynomial has no degree): 4³ − 1 = 63.

The answer is the count. ``check`` lists every coefficient triple and keeps those with a degree ≤ d.
"""

from itertools import product

PARAMS = {"n": 4, "d": 2}
ANSWER = 63
VARIANTS = [{"n": 2}, {"n": 5, "d": 1}, {"d": 3}]
NOTE = ("The paper prints no answer line to copy; the key gives 63, treating the zero polynomial as having no degree (counting it "
        "gives 64). Recorded as 63.")


def solve(n=4, d=2):
    return n ** (d + 1) - 1


def check(n=4, d=2):
    def degree(c):
        nz = [i for i, a in enumerate(c) if a % n]
        return max(nz) if nz else None

    return sum(1 for c in product(range(n), repeat=d + 1) if degree(c) is not None and degree(c) <= d)
