"""ข้อ 26 — f(25)/f(15) = 1.2 · √0.3/√1.2 = 1.2 · 1/2 = 0.6.

``check`` works out both populations; c is the last growth factor."""
from math import sqrt

PARAMS = {'c': 0.3}
ANSWER = 0.6
VARIANTS = [{'c': 0.7}]


def solve(c=0.3):
    return sqrt(1.2 * c)


def check(c=0.3):
    def f(x):
        if x <= 10:
            return 100 * 1.1 ** (x / 10)
        if x <= 20:
            return f(10) * 1.2 ** ((x - 10) / 10)
        return f(20) * c ** ((x - 20) / 10)
    return f(25) / f(15)
