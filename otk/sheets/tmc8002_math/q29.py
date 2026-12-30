"""ข้อ 29 — f = 1 only at 1/2, then 1/4 and 1/8 are the least choices: 400/8 = 50.

``check`` tests the multiples of 1/64; n is the number of steps."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 50
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 400 / 2 ** n


def check(n=3):
    def f(x):
        return 2 * x if 2 * x <= 1 else 2 * (1 - x)
    for k in range(1, 64):
        y = Fraction(k, 64)
        for _ in range(n):
            y = f(y)
        if y == 1:
            return float(400 * Fraction(k, 64))
    raise ValueError('no x')
