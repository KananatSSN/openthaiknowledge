"""ข้อ 26 — three dice, at least one above 4: 1 − (4/6)³ = 152/216.

The answer is the probability. ``check`` lists all 216 rolls."""

PARAMS = {'dice': 3, 'above': 4}
ANSWER = 152 / 216
VARIANTS = [{'dice': 2}, {'above': 5}, {'dice': 4, 'above': 3}]
TOL = 1e-12


def solve(dice=3, above=4):
    return 1 - (above / 6) ** dice


def check(dice=3, above=4):
    from itertools import product
    return sum(1 for t in product(range(1, 7), repeat=dice) if max(t) > above) / 6 ** dice
