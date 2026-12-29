"""ข้อ 23 — the determinant is (n + 1)/n + 1, which tends to 2.

The printed key says 1. ``check`` works the determinant out for a large n."""
PARAMS = {'k': 1}                               # the lower left entry is −k/n
ANSWER = 2
TOL = 1e-5
VARIANTS = [{'k': 2}, {'k': 3}]


def solve(k=1):
    return 1 + k


def check(k=1):
    n = 10 ** 7
    return (1 / n) * (n + 1) - n * (-k / n)
