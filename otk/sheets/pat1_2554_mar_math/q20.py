"""ข้อ 20 — f(t) = (1/t − 3)/2, f″(t) = 1/t³ and f″(½) = 8.

½ is ``t``. ``check`` takes second differences."""
from fractions import Fraction

PARAMS = {'t': Fraction(1, 2)}
ANSWER = 8
TOL = 1e-6
VARIANTS = [{'t': 1}, {'t': Fraction(-1, 2)}, {'t': 2}]


def solve(t):
    return 1 / Fraction(t) ** 3


def check(t):
    def f(u):
        x = (1 / u - 3) / 2
        assert 1 / (2 * x + 3) == u
        return x
    second = lambda h: (f(t + h) - 2 * f(Fraction(t)) + f(t - h)) / h ** 2
    h = Fraction(1, 1000)
    return float((4 * second(h) - second(2 * h)) / 3)
