"""ข้อ 75 — x² + xy − 2y² = 0 gives x = y or x = −2y: y/x is 1 or −1/2, two members.

``check`` tests pairs of whole numbers; k is the 2 in 2y."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 0}]


def solve(k=2):
    # t = x/y: t² + t − k = 0 with t ≠ 0, −1
    root = (1 + 4 * k) ** 0.5
    return len({t for t in ((-1 + root) / 2, (-1 - root) / 2) if t not in (0, -1)})


def check(k=2):
    A = set()
    for x in range(-30, 31):
        for y in range(-30, 31):
            if x and y and x + y and Fraction(x, y) == Fraction(k * y, x + y):
                A.add(Fraction(y, x))
    return len(A)
