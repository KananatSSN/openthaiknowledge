"""ข้อ 2 — x² − x = 2 gives the solutions 2 and −1, whose sum 1 is positive.

``check`` finds the solutions with exact fractions; linear is the factor of −x in x² − x."""
from fractions import Fraction

PARAMS = {'linear': 1}
ANSWER = 'a + b > 0'
VARIANTS = [{'linear': -1}]


def solve(linear=1):
    return 'a + b > 0' if linear > 0 else 'a + b < 0'


def check(linear=1):
    left = 1 / (2 + 1 / (5 + Fraction(1, 2)))
    found = []
    for k in range(-40, 41):
        x = Fraction(k, 4)
        d = x * x - linear * x
        if d and 5 + 1 / d and 2 + 1 / (5 + 1 / d) and 1 / (2 + 1 / (5 + 1 / d)) == left:
            found.append(x)
    assert len(found) == 2
    s = sum(found)
    return 'a + b > 0' if s > 0 else 'a + b < 0' if s < 0 else 'a + b = 0'
