"""ข้อ 25 — f = x³ − 3x² + C; continuity at −1 means f(−1) = −4 + C = 4, so C = 8; the local minimum is at x = 2: f(2) = 4.

The answer is the relative minimum of f. ``check`` finds C by bisection and the minimum by scanning f on
(0, 5)."""

from fractions import Fraction

PARAMS = {'p': 3, 'q': -6, 'k': 5}
ANSWER = 4
VARIANTS = [{'k': 9}, {'p': 3, 'q': -12, 'k': 0}, {'p': 6, 'q': -6, 'k': 2}]


def solve(p=3, q=-6, k=5):
    F = lambda x, C: Fraction(p, 3) * x ** 3 + Fraction(q, 2) * x ** 2 + C
    C = (-1 + k) - F(-1, 0)
    xm = Fraction(-q, p)                              # f′ = x(px + q): minimum at −q/p > 0
    return F(xm, C)


def check(p=3, q=-6, k=5):
    F = lambda x, C: p / 3 * x ** 3 + q / 2 * x ** 2 + C
    lo, hi = -1e4, 1e4
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(-1, mid) < k - 1 else (lo, mid)
    C = lo
    xs = [i / 10000 for i in range(1, 50000)]
    return min(F(x, C) for x in xs)
