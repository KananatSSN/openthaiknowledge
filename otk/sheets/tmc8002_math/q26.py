"""ข้อ 26 — x = 10/21 and x = 11/21, sum 1.

``check`` searches the fractions with denominator 84; both = False asks for the larger solution only."""
from fractions import Fraction

PARAMS = {'both': True}
ANSWER = 1
VARIANTS = [{'both': False}]


def solve(both=True):
    return 1 if both else 11 / 21


def check(both=True):
    def f(x):
        return 2 * x if 2 * x <= 1 else 2 * (1 - x)
    found = [Fraction(k, 84) for k in range(1, 84) if f(Fraction(k, 84)) == Fraction(20, 21)]
    return float(sum(found) if both else max(found))
