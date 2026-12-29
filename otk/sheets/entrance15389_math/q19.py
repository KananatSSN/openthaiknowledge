"""ข้อ 19 — log₃ x² = log₃ 4 gives x = 2; y = (3 ln 2 − ln 3)/(2 ln 2 − ln 3) = 3.4.

``check`` solves both equations by halving."""
from math import log

PARAMS = {'k': 4}                               # log₃ k
ANSWER = '2'
VARIANTS = [{'k': 25}]


def _pick(x, y):
    truth = (0 < y < x, 0 < x < y, y < 0 < x, x == y > 0)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)


def solve(k=4):
    return _pick(k ** 0.5, (3 * log(2) - log(3)) / (2 * log(2) - log(3)))


def check(k=4):
    def root(f, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < 0 else (lo, m)
        return lo
    x = root(lambda t: 2 * log(0.5, 3) * log(t, 0.5) - log(k, 3), 1e-6, 1e3)
    y = root(lambda t: (2 * t - 3) * log(2) - (t - 1) * log(3), -50.0, 50.0)
    return _pick(x, y)
