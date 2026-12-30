"""ข้อ 15 — Multiplying out gives A = 0 and B = 2, so A² + B² = 4.

``check`` finds A and B from the values at x = 2 and x = 3; last is the exponent 5 of the third factor."""
from fractions import Fraction

PARAMS = {'last': 5}
ANSWER = 4
VARIANTS = [{'last': 4}]


def product(last):
    out = [1]
    for e in (2, 3, last):
        f = [1, -1] + [0] * (e - 1)
        f[e] += 1
        new = [0] * (len(out) + e)
        for i, a in enumerate(out):
            for j, b in enumerate(f):
                new[i + j] += a * b
        out = new
    return out


def solve(last=5):
    c = product(last)
    return c[last + 3] ** 2 + c[last + 2] ** 2


def check(last=5):
    c = product(last)
    c[last + 3] = c[last + 2] = 0
    left = [Fraction((x * x - x + 1) * (x ** 3 - x + 1) * (x ** last - x + 1) - sum(k * x ** i for i, k in enumerate(c)), x ** (last + 2))
            for x in (2, 3)]
    a = left[1] - left[0]                                   # each side is ax + b
    return a ** 2 + (left[0] - 2 * a) ** 2

