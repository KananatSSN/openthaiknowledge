"""ข้อ 30 — the girls' mean is 50; 40 · 25 = 22 · 16 + 18s² gives s² = 36, so the coefficient of variation is 6/50 = 0.12.

``check`` builds a boys' list, then finds by bisection the spread of a girls' list that gives the class figures."""
import math
from fractions import Fraction

PARAMS = {'n': 40, 'mean': 50, 'sd': 5, 'boys': 22, 'b_mean': 50, 'b_sd': 4}
ANSWER = Fraction(3, 25)
VARIANTS = [{'b_sd': 3}, {'b_mean': 48}, {'n': 50, 'mean': 60, 'sd': 6, 'boys': 20, 'b_mean': 63, 'b_sd': 5}]


def solve(n, mean, sd, boys, b_mean, b_sd):
    g = n - boys
    g_mean = Fraction(n * mean - boys * b_mean, g)
    squares = n * (sd ** 2 + mean ** 2) - boys * (b_sd ** 2 + b_mean ** 2)
    return math.sqrt(squares / Fraction(g) - g_mean ** 2) / g_mean


def check(n, mean, sd, boys, b_mean, b_sd):
    spread = lambda xs: math.sqrt(sum((x - sum(xs) / len(xs)) ** 2 for x in xs) / len(xs))
    b = [b_mean + b_sd * (-1) ** i for i in range(boys)]
    g = n - boys
    g_mean = (n * mean - sum(b)) / g
    girls = lambda s: [g_mean + s * (-1) ** i for i in range(g)]
    lo, hi = 0.0, 100.0
    for _ in range(80):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if spread(b + girls(s)) < sd else (lo, s)
    return spread(girls(lo)) / g_mean
