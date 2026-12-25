"""ข้อ 34 — the limit is f′(1)/f′(4) = 1 ÷ 5/16 = 16/5.

4 is ``t``. ``check`` uses f(x) = √x − 1/√x and a small h."""
import math
from fractions import Fraction

PARAMS = {'t': 4}
ANSWER = Fraction(16, 5)
TOL = 1e-5
VARIANTS = [{'t': 1}, {'t': 9}, {'t': Fraction(1, 4)}]


def solve(t):
    r = math.sqrt(t)
    return 2 / (1 / r + 1 / r ** 3)


def check(t):
    f = lambda x: math.sqrt(x) - 1 / math.sqrt(x)
    h = 1e-5
    return (f(1 + h) - f(1 - h)) / (f(float(t) + h) - f(float(t) - h))
