"""ข้อ 63 — On [0, 1] the root is 1 − x², so the integral is 2 + 2/3 = 8/3.

``check`` adds strips of the printed function."""
from math import sqrt

PARAMS = {'c': 2}
ANSWER = 8 / 3
VARIANTS = [{'c': 3}]
TOL = 1e-4


def solve(c=2):
    return c + 1 - 1 / 3


def check(c=2):
    n = 20000
    return sum(c + sqrt(max(0, x ** 4 - 2 * x * x + 1)) for x in ((i + 0.5) / n for i in range(n))) / n
