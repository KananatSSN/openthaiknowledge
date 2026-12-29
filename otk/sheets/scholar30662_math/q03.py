"""ข้อ 3 — P(x) = (mx + n)² with P(5) = P(−5) = 5 is x²/5: ⌊0.2⌋ + 7.2 = 7.2, rounded up to 8.

As printed, P = kx² + 5 − 25k fits for every k < 5/9, so the square of a first-degree polynomial is assumed. ``check``
solves for m and n from the signs of the two roots; v is the common value."""
from fractions import Fraction
from math import ceil, floor, sqrt

PARAMS = {'v': 5}
ANSWER = 8
VARIANTS = [{'v': 10}]


def solve(v=5):
    k = Fraction(v, 25)
    return ceil(floor(k) + 36 * k)


def check(v=5):
    found = set()
    for a in (1, -1):
        for b in (1, -1):
            m, n = (a - b) * sqrt(v) / 10, (a + b) * sqrt(v) / 2
            if abs(m) > 1e-9:
                assert (4 * m + n) ** 2 > 0
                found.add(ceil(floor((m + n) ** 2) + (6 * m + n) ** 2 - 1e-12))
    assert len(found) == 1
    return found.pop()
