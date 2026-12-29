"""ข้อ 12 — The mean is 14 and the variance (32 + 12 + 16 + 36)/10 = 9.6: s = 3.098.

``check`` uses the squares of the marks."""
from math import sqrt

PARAMS = {'f': (2, 3, 4, 1)}
ANSWER = sqrt(9.6)
VARIANTS = [{'f': (1, 1, 1, 1)}]
_X = (10, 12, 16, 20)


def solve(f=(2, 3, 4, 1)):
    n = sum(f)
    m = sum(a * b for a, b in zip(_X, f)) / n
    return sqrt(sum(b * (a - m) ** 2 for a, b in zip(_X, f)) / n)


def check(f=(2, 3, 4, 1)):
    x = [a for a, b in zip(_X, f) for _ in range(b)]
    return sqrt(sum(v * v for v in x) / len(x) - (sum(x) / len(x)) ** 2)
