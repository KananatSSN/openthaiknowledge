"""ข้อ 3 — √(x/8) = 4/5 − 11/20 = 1/4, so x = 8/16 = 1/2, in [0, 2).

The answer is x. ``check`` halves an interval."""
from fractions import Fraction

PARAMS = {'plus': (11, 20), 'cube': (4, 5), 'under': 8}
ANSWER = Fraction(1, 2)
VARIANTS = [{'plus': (3, 10)}, {'under': 20}, {'cube': (3, 2), 'plus': (1, 4)}]


def solve(plus=(11, 20), cube=(4, 5), under=8):
    return under * (Fraction(*cube) - Fraction(*plus)) ** 2


def check(plus=(11, 20), cube=(4, 5), under=8):
    right = (cube[0] ** 3 / cube[1] ** 3) ** (1 / 3)
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x / under) ** 0.5 + plus[0] / plus[1] < right else (lo, x)
    return lo
