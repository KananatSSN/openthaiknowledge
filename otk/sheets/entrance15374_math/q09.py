"""ข้อ 9 — with t = 2ˣ: 4t² − 9t + 2 = (4t − 1)(t − 2), so a = −2, b = 1 and log₂√(4 + 4) = 3/2.

``check`` halves intervals of x to find the two solutions."""
from math import log2, sqrt

PARAMS = {'m': 9, 'c': 2}
ANSWER = 1.5
VARIANTS = [{'m': 17, 'c': 4}, {'m': 33, 'c': 8}]


def solve(m=9, c=2):
    s = sqrt(m * m - 16 * c)
    a, b = log2((m - s) / 8), log2((m + s) / 8)
    return log2(sqrt(a * a + 4 * b * b))


def check(m=9, c=2):
    def f(x):
        return 2 ** (2 * x + 2) - m * 2 ** x + c
    middle = log2(m / 8)                # the least value of f
    ends = []
    for out in (-30.0, 30.0):
        inn = middle
        for _ in range(120):
            mid = (out + inn) / 2
            out, inn = (mid, inn) if f(mid) > 0 else (out, mid)
        ends.append(out)
    return log2((ends[0] ** 2 + 4 * ends[1] ** 2) ** 0.5)
