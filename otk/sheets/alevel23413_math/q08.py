"""ข้อ 8 — 2x + 3 runs from 1 to 5, so 1/(2x + 3) runs from 1/5 to 1.

The answer gives the ends of the range. ``check`` samples the function."""
from fractions import Fraction

PARAMS = {'m': 2, 'c': 3}
ANSWER = (Fraction(1, 5), 1)
VARIANTS = [{'c': 5}, {'m': 4, 'c': 6}, {'m': -1}]


def solve(m=2, c=3):
    lo, hi = c - abs(m), c + abs(m)
    assert lo > 0
    return (Fraction(1, hi), Fraction(1, lo))


def check(m=2, c=3):
    y = [1 / (m * Fraction(k, 100) + c) for k in range(-100, 101)]
    return (min(y), max(y))
