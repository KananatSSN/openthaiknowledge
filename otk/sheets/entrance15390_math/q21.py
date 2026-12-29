"""ข้อ 21 — with u = 2^(x + ½): u² − 12u + 32 = 0, u = 4 or 8, x = 3/2 or 5/2.

``check`` finds the roots in the exponents by sign changes."""
from math import log2

PARAMS = {'q': 32}
ANSWER = 4
VARIANTS = [{'q': 20}, {'q': 27}]


def solve(q=32):
    return log2(q) - 1                          # the two values of x + ½ add to log₂ q


def check(q=32):
    def f(x):
        return 2 ** (2 * x + 1) - 9 * 2 ** (x + 0.5) + q - 3 * 2 ** (x + 0.5)
    out, n = 0, 97
    for i in range(-5 * n, 6 * n):
        lo, hi = i / n + 0.003, (i + 1) / n + 0.003
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(100):
                m = (lo + hi) / 2
                if (f(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            out += lo
    return out
