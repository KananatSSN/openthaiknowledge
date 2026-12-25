"""ข้อ 25 — [0.74] = 0, [2.9] = 2 and [−9.4] = −10, so f(2.4) = 0 + 2 − 1 = 1.

``check`` finds each [t] by counting whole numbers up from far below."""
import math
from fractions import Fraction

PARAMS = {'x': Fraction(12, 5)}
ANSWER = 1
VARIANTS = [{'x': Fraction(37, 5)}, {'x': Fraction(-13, 10)}, {'x': 25}]


def solve(x):
    return 10 * math.floor(Fraction(x + 5) / 10) + math.floor(x + Fraction(1, 2)) + Fraction(math.floor(5 - 6 * x), 10)


def check(x):
    def step(t):
        n = -1000
        while n + 1 <= t:
            n += 1
        return n
    return 10 * step(Fraction(x + 5, 10)) + step(x + Fraction(1, 2)) + Fraction(step(5 - 6 * x), 10)
