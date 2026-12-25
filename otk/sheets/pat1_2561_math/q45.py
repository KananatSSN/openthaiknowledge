"""ข้อ 45 — the nested fraction collapses to f(x) = 1 + x, so the sum is 60(1 + a) + 1830 = 2250 and a = 6.

There are ``n`` terms adding to ``total``. ``check`` evaluates the nested fraction as printed and bisects for a."""
from fractions import Fraction

PARAMS = {'n': 60, 'total': 2250}
ANSWER = 6
VARIANTS = [{'total': 2190}, {'n': 20, 'total': 300}, {'n': 10, 'total': 100}]


def solve(n, total):
    return (total - Fraction(n * (n + 1), 2)) / n - 1


def check(n, total):
    f = lambda x: 1 - 1 / (1 - 1 / (1 - 1 / (1 + x)))
    lo, hi = 0.0, float(total)
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if sum(f(k + a) for k in range(1, n + 1)) < total else (lo, a)
    return lo
