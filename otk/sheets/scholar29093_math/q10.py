"""ข้อ 10 — Critical points x² = a²/3 lie on y = −x when x² − a² = −1, so a² = 3/2 and a = ±√6/2 (the positive one is returned).

``check`` bisects for a with the critical value itself; the line is y = −kx."""
from math import sqrt

PARAMS = {'k': 1}
ANSWER = 6 ** 0.5 / 2
VARIANTS = [{'k': 6}]


def solve(k=1):
    return sqrt(3 * k / 2)


def check(k=1):
    def ratio(a):
        x = a / sqrt(3)
        return x * (x - a) * (x + a) / x
    lo, hi = 1e-6, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if ratio(a) > -k else (lo, a)
    assert abs(ratio(-lo) - ratio(lo)) < 1e-9
    return lo
