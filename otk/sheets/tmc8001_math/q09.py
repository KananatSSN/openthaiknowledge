"""ข้อ 9 — x² − x + k has no real roots, x² − x − k has two with product −k, for k = 1, 3, …, 2563 (1282 numbers): the product is
1 · 3 · 5 ⋯ 2563, none of the four options.

``check`` compares logarithms and signs of the product of the roots; n is 2564."""
from math import lgamma, log, sqrt

PARAMS = {'n': 2564}
ANSWER = 'ไม่มี'
VARIANTS = [{'n': 2}]


def solve(n=2564):
    # for n = 2 the product is −1 = −(n/2)!
    return 'ไม่มี' if n > 2 else '−(n/2)!'


def check(n=2564):
    size, sign = 0.0, 1
    for k in range(1, n + 1):
        c = -k if k % 2 else k
        if 1 - 4 * c > 0:
            for s in (-1, 1):
                x = (1 + s * sqrt(1 - 4 * c)) / 2
                size += log(abs(x))
                sign = -sign if x < 0 else sign
    options = {'−n!': (-1, lgamma(n + 1)), '−(n/2)!': (-1, lgamma(n / 2 + 1)), '(n/2)!': (1, lgamma(n / 2 + 1)), 'n!': (1, lgamma(n + 1))}
    return ', '.join(k for k, (s, v) in options.items() if s == sign and abs(v - size) < 1e-6) or 'ไม่มี'
