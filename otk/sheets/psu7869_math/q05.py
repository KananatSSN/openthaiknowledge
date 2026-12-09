"""ข้อ 5 — the seven readings are x + 2, x + 3, x + 1, x + 2, x, x + 2, x + 4 (grid steps of 1 °C): 7x + 14 = 7 × 27, x = 25.

The answer is x. ``check`` tries every x."""

from fractions import Fraction

PARAMS = {'steps': (2, 3, 1, 2, 0, 2, 4), 'mean': 27}
ANSWER = 25
VARIANTS = [{'mean': 30}, {'steps': (1, 1, 1, 1, 1, 1, 1)}, {'steps': (0, 7, 0, 7, 0, 0, 7)}]


def solve(steps=(2, 3, 1, 2, 0, 2, 4), mean=27):
    v = Fraction(7 * mean - sum(steps), 7)
    return int(v) if v.denominator == 1 else float(v)


def check(steps=(2, 3, 1, 2, 0, 2, 4), mean=27):
    for x in range(-100, 100):
        if sum(x + s for s in steps) == 7 * mean:
            return x
    return None
