"""ข้อ 35 — f = (1/2) ln x has slope 1/2 at (1, 0): y = (1/2)(x − 1).

``check`` finds the slope numerically; k is the index of the root."""
from math import log

PARAMS = {'k': 2}
ANSWER = 'y = (1/2)(x − 1)'
VARIANTS = [{'k': 3}]


def solve(k=2):
    return f'y = (1/{k})(x − 1)'


def check(k=2):
    h = 1e-6
    slope = (log((1 + h) ** (1 / k)) - log((1 - h) ** (1 / k))) / (2 * h)
    n = round(1 / slope)
    assert abs(slope - 1 / n) < 1e-6
    return f'y = (1/{n})(x − 1)'
