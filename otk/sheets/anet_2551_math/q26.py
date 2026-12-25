"""ข้อ 26 — A = (−3, 1) and B = [−⅓, 1], so A − B = (−3, −⅓) and 3|a + b| = 10.

``k`` is the 2 of 2|x|, at most 2. ``check`` tests 30ths."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 10
VARIANTS = [{'k': Fraction(3, 2)}, {'k': 1}, {'k': Fraction(1, 2)}]


def solve(k):
    return 3 * abs(-3 - 1 / Fraction(k + 1))


def check(k):
    step = Fraction(1, 30)
    X = [x for x in (n * step for n in range(-200, 201)) if x * x + 2 * x - 3 < 0 and not x + 1 >= k * abs(x)]
    assert len(X) == (X[-1] - X[0]) / step + 1
    return 3 * abs(X[0] - step + X[-1] + step)
