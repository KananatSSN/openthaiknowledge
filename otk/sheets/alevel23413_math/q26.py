"""ข้อ 26 — f(0) = b − 1 = 0 gives b = 1, f(−1) = 1 − 1/a = −1 gives a = 1/2, and f(2) = 1 − 1/4 = 0.75.

``check`` tries a in twelfths."""
from fractions import Fraction

PARAMS = {'f0': 0, 'fm': -1, 'x': 2}
ANSWER = 0.75
VARIANTS = [{'fm': -3}, {'x': 3}, {'f0': 2, 'fm': -1}]


def solve(f0=0, fm=-1, x=2):
    b = f0 + 1
    return b - Fraction(1, b - fm) ** x


def check(f0=0, fm=-1, x=2):
    b = f0 + 1
    a, = [a for a in (Fraction(k, 12) for k in range(1, 200)) if b - 1 / a == fm]
    return b - a ** x
