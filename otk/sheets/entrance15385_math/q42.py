"""ข้อ 42 — 2 log₃ x = log₃ 4 gives x = 2, and y = ln(3/8)/ln(3/4) = 3.41.

``check`` finds both by halving."""
from math import log

PARAMS = {'n': 4}
ANSWER = '2'
VARIANTS = [{'n': 16}]


def _pick(x, y):
    return ', '.join(str(i) for i, t in enumerate((y < 0 < x, 0 < x < y, 0 < y < x, 0 < x == y), 1) if t)


def solve(n=4):
    return _pick(n ** 0.5, log(3 / 8) / log(3 / 4))


def check(n=4):
    lo, hi = 1e-6, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 * log(0.5) / log(3) * log(x) / log(0.5) < log(n) / log(3) else (lo, x)
    a, b = -20.0, 20.0
    for _ in range(200):
        y = (a + b) / 2
        a, b = (y, b) if 3 ** (y - 1) > 2 ** (2 * y - 3) else (a, y)
    return _pick(lo, a)
