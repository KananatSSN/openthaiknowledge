"""ข้อ 17 — The integrand is (x − 1)/√x: [2x^(3/2)/3 − 2√x] from 1 to 4 is 8/3.

``check`` applies Simpson's rule to the printed integrand; b is the upper limit."""
from math import sqrt

PARAMS = {'b': 4}
ANSWER = 8 / 3
VARIANTS = [{'b': 9}]


def solve(b=4):
    r = sqrt(b)
    return 2 * r ** 3 / 3 - 2 * r + 4 / 3


def check(b=4):
    def f(x):
        return (x * x - 1) / (x * sqrt(x) + sqrt(x))
    n = 2000
    h = (b - 1) / n
    return h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * f(1 + k * h) for k in range(n + 1))
