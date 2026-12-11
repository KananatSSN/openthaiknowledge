"""ข้อ 30 — y = ax + b meets y = 8x + 1 at (0, 1) only when b = 1 (and a ≠ 8, true for every a in A): 10 of 100 pairs, 1/10.

The answer is the probability. ``check`` intersects every pair of lines."""

from fractions import Fraction

PARAMS = {'A': (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5), 'm': 8, 'c': 1}
ANSWER = Fraction(1, 10)
VARIANTS = [{'m': 3}, {'c': 7}, {'A': (1, 2, 3, 4), 'm': 2, 'c': 3}]


def solve(A=PARAMS['A'], m=8, c=1):
    good = sum(1 for a in A for b in A if b == c and a != m)
    return Fraction(good, len(A) ** 2)


def check(A=PARAMS['A'], m=8, c=1):
    good = 0
    for a in A:
        for b in A:
            if a == m:
                continue
            x = Fraction(c - b, a - m)
            good += x == 0 and a * x + b == c
    return Fraction(good, len(A) ** 2)
