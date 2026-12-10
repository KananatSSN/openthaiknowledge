"""ข้อ 17 — working back from 3: (3 + 2)·2 = 10, (10 + 3)·2 = 26, (26 + 4)·2 = 60.

The answer is the first number of sweets. ``check`` tries every start."""

from fractions import Fraction

PARAMS = {'extras': (4, 3, 2), 'left': 3}
ANSWER = 60
VARIANTS = [{'left': 5}, {'extras': (2, 2, 2)}, {'extras': (6, 4, 2), 'left': 1}]


def solve(extras=(4, 3, 2), left=3):
    x = left
    for e in reversed(extras):
        x = (x + e) * 2
    return x


def check(extras=(4, 3, 2), left=3):
    for start in range(1, 10 ** 4):
        x = Fraction(start)
        for e in extras:
            x = x - (x / 2 + e)
        if x == left:
            return start
    return None
