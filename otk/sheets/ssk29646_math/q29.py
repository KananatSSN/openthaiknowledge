"""ข้อ 1.29 — two yellows without replacement: 2/5 × 1/4 = 1/10.

The answer is the probability. ``check`` lists ordered pairs."""

from fractions import Fraction

PARAMS = {'red': 3, 'yellow': 2}
ANSWER = 0.1
VARIANTS = [{'yellow': 3}, {'red': 5}, {'red': 1, 'yellow': 4}]
TOL = 1e-12


def solve(red=3, yellow=2):
    n = red + yellow
    return float(Fraction(yellow, n) * Fraction(yellow - 1, n - 1))


def check(red=3, yellow=2):
    from itertools import permutations
    balls = ["r"] * red + ["y"] * yellow
    pairs = list(permutations(range(len(balls)), 2))
    return sum(1 for i, j in pairs if balls[i] == balls[j] == "y") / len(pairs)
