"""ข้อ 3 — with t = 3ˣ: t² + 3 = (10/√3)t, whose roots multiply to 3, so the x add to 1.

``check`` finds both roots of the exponents by halving."""
from math import log

PARAMS = {'c': 3}
ANSWER = 1
TOL = 1e-8
VARIANTS = [{'c': 1}, {'c': 2}]


def solve(c=3):
    return log(c) / log(3)


def check(c=3):
    def f(x):
        return 3 ** (2 * x) + c - 2 * 5 * 3 ** (x - 0.5)
    mid, out = log(5 / 3 ** 0.5) / log(3), 0    # the least value is at 3ˣ = 5/√3
    for far in (-30.0, 30.0):
        a, b = far, mid
        for _ in range(200):
            m = (a + b) / 2
            a, b = (m, b) if f(m) > 0 else (a, m)
        out += a
    return out
