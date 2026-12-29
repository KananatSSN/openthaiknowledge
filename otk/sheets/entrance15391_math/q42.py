"""ข้อ 42 — t + 1/t = 13/6 gives t = 3/2 or 2/3, so x = 9/13 or 4/13.

``check`` finds the sign changes between 0 and 1 and bisects."""
from math import sqrt

PARAMS = {'s': 1}                               # x/(s − x) and (s − x)/x
ANSWER = 1
VARIANTS = [{'s': 2}]


def solve(s=1):
    return sum(s * t * t / (1 + t * t) for t in (3 / 2, 2 / 3))


def check(s=1):
    def g(x):
        return sqrt(x / (s - x)) + sqrt((s - x) / x) - 13 / 6
    total, n = 0, 97
    for k in range(1, n - 1):
        a, b = s * k / n, s * (k + 1) / n
        if g(a) * g(b) < 0:
            for _ in range(80):
                c = (a + b) / 2
                a, b = (a, c) if g(a) * g(c) <= 0 else (c, b)
            total += a
    return total
