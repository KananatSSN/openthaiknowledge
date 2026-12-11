"""ข้อ 2 — f(4) = ||1| − 3| = 2 and f(−4) = |7 − 3| = 4, so (2 − 4)/2 = −1.

The answer is (f(u) − f(v))/2 for f(x) = ||x − k| − k|. ``solve`` works case by case; ``check`` uses ``abs``."""

from fractions import Fraction

PARAMS = {'k': 3, 'u': 4, 'v': -4}
ANSWER = -1
VARIANTS = [{'k': 5}, {'u': 10, 'v': 1}, {'k': 1, 'u': -2, 'v': 2}]


def _f(x, k):
    inner = x - k if x >= k else k - x
    return inner - k if inner >= k else k - inner


def solve(k=3, u=4, v=-4):
    return Fraction(_f(u, k) - _f(v, k), 2)


def check(k=3, u=4, v=-4):
    f = lambda x: abs(abs(x - k) - k)
    return (f(u) - f(v)) / 2
