"""ข้อ 28 — 2(1 − x₄/x₅) = 1/5.

``check`` builds the points one after the other; c is the 4 of 4/x."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = 9
VARIANTS = [{'c': 2}]


def solve(c=4):
    return 10 * (1 - Fraction(2, 5 * c))


def check(c=4):
    x = [Fraction(3)]
    for n in range(2, 6):
        # (x_n - x_(n-1)) * (c / x_n) / 2 = 1 / n
        x.append(x[-1] / (1 - Fraction(2, c * n)))
    assert (x[4] - x[3]) * c / x[4] / 2 == Fraction(1, 5)
    return 10 * x[3] / x[4]

