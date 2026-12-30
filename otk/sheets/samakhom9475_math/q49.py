"""ข้อ 49 — 4a − 2b = 16 and 4a + 2b = 8 give a = 3, b = −2: the sum is 1.

``check`` searches whole numbers that join the pieces (the printed bound 23 is read as 2); k is the 6 in 6x − 4."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 1
VARIANTS = [{'k': 4}]


def solve(k=6):
    a, b = Fraction(16 + 2 * k - 4, 8), Fraction(2 * k - 4 - 16, 4)
    return float(a + b)


def check(k=6):
    halves = [Fraction(n, 2) for n in range(-60, 61)]
    found = [(a, b) for a in halves for b in halves if 4 * a - 2 * b == -6 * -2 + 4 and 4 * a + 2 * b == k * 2 - 4]
    assert len(found) == 1
    return float(sum(found[0]))
