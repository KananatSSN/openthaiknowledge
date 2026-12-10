"""ข้อ 12 — working back from none: D had 1, C had 3, B had 7 and A started with 15.

The answer is the first number of eggs. ``check`` tries every start."""

from fractions import Fraction

PARAMS = {'people': 4}
ANSWER = 15
VARIANTS = [{'people': 3}, {'people': 5}, {'people': 6}]


def solve(people=4):
    x = 0
    for _ in range(people):
        x = 2 * x + 1
    return x


def check(people=4):
    for start in range(1, 10 ** 4):
        x = Fraction(start)
        for _ in range(people):
            x -= x / 2 + Fraction(1, 2)
        if x == 0:
            return start
    return None
