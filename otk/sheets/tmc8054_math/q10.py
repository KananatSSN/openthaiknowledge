"""ข้อ 10 — 25/54 · 55 = 25.46…, so the value is 25 (the paper's example [6/7] = 1 is a misprint for 0).

``check`` adds the fractions; n is the 10."""
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = 25
VARIANTS = [{'n': 20}]


def solve(n=10):
    return 25 * n * (n + 1) // 108


def check(n=10):
    s, k = sum((Fraction(25, 54) * i for i in range(1, n + 1)), Fraction(0)), 0
    while k + 1 <= s:
        k += 1
    return k

