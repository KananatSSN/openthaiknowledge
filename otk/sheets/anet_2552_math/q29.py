"""ข้อ 29 — 4 above the axis on [−2, 0] and 7/4 below it on [0, 1]: 5.75.

``b`` is the right end 1, at most 2. ``check`` adds thin strips."""
from fractions import Fraction

PARAMS = {'b': 1}
ANSWER = Fraction(23, 4)
TOL = 1e-5
VARIANTS = [{'b': 0}, {'b': 2}, {'b': Fraction(1, 2)}]


def solve(b):
    return 4 + 2 * b * b - Fraction(b) ** 4 / 4


def check(b):
    n = 4000
    h = (float(b) + 2) / n
    return h * sum(abs(x ** 3 - 4 * x) for x in (-2 + (k + 0.5) * h for k in range(n)))
