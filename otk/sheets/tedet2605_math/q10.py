"""ข้อ 10 — The fraction is 3 + 2√2, so x = 7 and y = −2.

``check`` searches the integers; n is the 10."""
from math import sqrt

PARAMS = {'n': 10}
ANSWER = 9
VARIANTS = [{'n': 12}]


def solve(n=10):
    return n - 3 + 2


def check(n=10):
    r = sqrt(2)
    return next(x - y for x in range(-30, 31) for y in range(-30, 31) if abs(x + (2 + r) / (2 - r) - n + y * r) < 1e-9)

