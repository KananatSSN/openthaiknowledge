"""ข้อ 15 — a = −2 for a finite limit, and b = 3/(2 · 2) = 3/4: a + b = −5/4.

``check`` takes a from the numerator at 1 and the limit numerically; c is the constant under the root."""
from math import sqrt

PARAMS = {'c': 1}
ANSWER = -5 / 4
VARIANTS = [{'c': 6}]
TOL = 1e-6


def solve(c=1):
    s = sqrt(3 + c)
    return -s + 3 / (2 * s)


def check(c=1):
    a, h = -sqrt(3 * 1 + c), 1e-5
    left = (sqrt(3 * (1 - h) + c) + a) / -h
    right = (sqrt(3 * (1 + h) + c) + a) / h
    return a + (left + right) / 2
