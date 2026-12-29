"""ข้อ 17 — (log(x − 10) + 1)(log(x − 1) − 2) = 0: x = 10.1 or 101.

``check`` finds the sign changes for x > 10 and bisects."""
from math import log10

PARAMS = {'m': 2}                               # the 2 on both sides
ANSWER = 111.1
VARIANTS = [{'m': 3}, {'m': 4}]


def solve(m=2):
    return 10.1 + 10 ** m + 1


def check(m=2):
    def g(t):                                   # t = log(x − 10)
        v = log10(10 ** t + 9)
        return t - m * t / v + 1 - m / v
    s, step = 0, 0.0137
    for k in range(-250, 350):
        a, b = k * step, (k + 1) * step
        if g(a) * g(b) < 0:
            for _ in range(80):
                c = (a + b) / 2
                a, b = (a, c) if g(a) * g(c) <= 0 else (c, b)
            s += 10 + 10 ** a
    return s
