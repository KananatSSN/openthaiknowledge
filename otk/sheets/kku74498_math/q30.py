"""ข้อ 30 — three dice, at least one 1: 1 − (5/6)³ = 91/216.

The answer is the probability. ``check`` lists all rolls."""

PARAMS = {'dice': 3, 'face': 1}
ANSWER = 91 / 216
VARIANTS = [{'dice': 2}, {'face': 6}, {'dice': 4}]
TOL = 1e-12


def solve(dice=3, face=1):
    return 1 - (5 / 6) ** dice


def check(dice=3, face=1):
    from itertools import product
    return sum(1 for t in product(range(1, 7), repeat=dice) if face in t) / 6 ** dice
