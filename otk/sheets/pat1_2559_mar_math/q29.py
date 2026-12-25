"""ข้อ 29 — the opposite is "first not white and eighth red": (2/8)(4/7) = 1/7, so the probability is 6/7.

The box has ``red``, ``white`` and ``green`` balls and all are drawn. ``check`` lists the first and last ball."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'red': 2, 'white': 3, 'green': 3}
ANSWER = Fraction(6, 7)
VARIANTS = [{'red': 3}, {'white': 1, 'green': 4}, {'red': 5, 'white': 2, 'green': 2}]


def solve(red, white, green):
    n = red + white + green
    return 1 - Fraction(red, n) * Fraction(n - 1 - white, n - 1)


def check(red, white, green):
    balls = 'r' * red + 'w' * white + 'g' * green
    ends = list(permutations(balls, 2))                  # by symmetry the first and last balls are any ordered pair
    return Fraction(sum(a == 'w' or b != 'r' for a, b in ends), len(ends))
