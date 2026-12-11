"""ข้อ 12 — with t = (x − 7)/(x + 3), t + 1/t < 0 exactly when t < 0, i.e. −3 < x < 7: the integers −2, …, 6, nine of them.

The answer is how many integers satisfy (x − p)/(x + q) + (x + q)/(x − p) < 0. ``check`` tests every integer."""

from fractions import Fraction

PARAMS = {'p': 7, 'q': 3}
ANSWER = 9
VARIANTS = [{'p': 2}, {'q': -1}, {'p': 20, 'q': 5}]


def solve(p=7, q=3):
    lo, hi = sorted((p, -q))
    return max(0, hi - lo - 1)


def check(p=7, q=3):
    n = 0
    for x in range(-1000, 1001):
        if x + q == 0 or x - p == 0:
            continue
        n += Fraction(x - p, x + q) + Fraction(x + q, x - p) < 0
    return n
