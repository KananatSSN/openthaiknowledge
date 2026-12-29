"""ข้อ 26 — F = (x − 1)³ only rises, so the greatest value is F(2) = 1.

``check`` adds areas up to each point of the interval."""
from fractions import Fraction as F

PARAMS = {'start': -1, 'end': 2}
ANSWER = 1
VARIANTS = [{'start': 0}, {'end': 3}]


def solve(start=-1, end=2):
    return start + end ** 3 - 3 * end ** 2 + 3 * end


def check(start=-1, end=2):
    def f(x):
        return 3 * x * x - 6 * x + 3
    h, v, best = F(1, 16), F(start), F(start)
    for i in range(16 * end):                   # Simpson's rule, exact for a quadratic
        x = i * h
        v += h / 6 * (f(x) + 4 * f(x + h / 2) + f(x + h))
        best = max(best, v)
    return best
