"""ข้อ 6 — f·g = 6x/(2x + 1) with x ≠ −1, −1/2: it never takes 3 (asymptote) nor 6 (its value at x = −1).

``check`` solves for x at many values y."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 'ℝ − {3, 6}'
VARIANTS = [{'k': 4}]


def solve(k=6):
    return f'ℝ − {{{k // 2}, {k}}}'


def check(k=6):
    missing = []
    for t in range(-80, 81):
        y = Fraction(t, 2)
        # y(2x + 1) = kx
        if k == 2 * y or y / (k - 2 * y) in (-1, Fraction(-1, 2)):
            missing.append(str(y))
    return 'ℝ − {' + ', '.join(missing) + '}'
