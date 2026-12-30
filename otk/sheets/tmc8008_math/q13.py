"""ข้อ 13 — a = −2, b = −1 refutes 1 and 2; a = −0.1, b = −0.05 refutes 3: all three are wrong.

The answer is the option letter; ``check`` tries a grid of fractions; low is the smallest value allowed for a."""
from fractions import Fraction

PARAMS = {'low': None}
ANSWER = 'E'
VARIANTS = [{'low': 0}]


def solve(low=None):
    # with a ≥ 0 also b > 0, so all three sums are positive
    return 'E' if low is None else 'D'


def check(low=None):
    grid = [Fraction(k, 20) for k in range(-60, 61)]
    good = [True] * 3
    for a in grid:
        for b in grid:
            if a < b and (low is None or a >= low):
                for i, v in enumerate((a ** 3 + b ** 3, a ** 3 + b ** 4, a ** 4 + b ** 3)):
                    good[i] &= v > 0
    return 'D' if sum(good) > 1 else 'ABC'[good.index(True)] if any(good) else 'E'

