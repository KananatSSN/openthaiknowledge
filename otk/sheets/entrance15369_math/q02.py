"""ข้อ 2 — the threes cancel and (2⁴ · 5⁸)ˣ = 2 · 5²: x = 1/4.

``check`` halves for x in the printed equation."""
from math import log

PARAMS = {'k': 25}                              # base of the third power, 75 = 3k
ANSWER = 0.25
TOL = 1e-8
VARIANTS = [{'k': 9}, {'k': 49}]


def solve(k=25):
    # (3x − 1)ln 2 + x ln 6 + (5x − 1)ln k = x ln 3k
    return (log(2) + log(k)) / (3 * log(2) + log(6) + 5 * log(k) - log(3 * k))


def check(k=25):
    lo, hi = -5.0, 5.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** (3 * x - 1) * 6 ** x * k ** (5 * x - 1) < (3 * k) ** x else (lo, x)
    return lo
