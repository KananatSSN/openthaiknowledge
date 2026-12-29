"""ข้อ 19 — with L = log₂ 5: x = −Ly and y(1 − L²) = 1 − L, so x − y = −1.

``check`` solves the two equations in logarithms by Cramer's rule."""
from math import log, log2

PARAMS = {'k': 2}                               # 5^(x + 1) · 2^y = k
ANSWER = '3'
VARIANTS = [{'k': 5}, {'k': 50}]


def _pick(d):
    return '1' if d < 1e-9 else '3' if abs(d - 1) < 1e-9 else '2' if d < 1 else '4'


def solve(k=2):
    return _pick(abs(log2(k / 5) / (1 - log2(5))))


def check(k=2):
    a, b = log(2), log(5)                       # ax + by = 0, bx + ay = ln k − b
    r, det = log(k) - b, a * a - b * b
    x, y = -b * r / det, a * r / det
    assert abs(2 ** x * 5 ** y - 1) < 1e-9 and abs(5 ** (x + 1) * 2 ** y - k) < 1e-9
    return _pick(abs(x - y))
