"""ข้อ 23 — log₅ x = 1 gives x = 5, and y = 2 log 5 ≈ 1.398; x/y ≈ 3.58.

``check`` solves the first equation for k = 2 by bisection."""
from math import log, log10

PARAMS = {'n': 625}                             # 10^(2y) = n
ANSWER = '4'
VARIANTS = [{'n': 10 ** 22}]


def _wrong(x, y):
    t = (5 < x + y < 7, 3 < x - y < 4, 0 < x * y < 10, 0 < x / y < 1 / 2)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)


def solve(n=625):
    return _wrong(5, log10(n) / 2)


def check(n=625):
    def root(g, lo, hi):
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        return lo
    x = root(lambda u: log(u) / log(2) * (log(2) / log(5)) - 1, 1, 100)
    y = root(lambda u: 100 ** u - n, 0, 50)
    return _wrong(x, y)
