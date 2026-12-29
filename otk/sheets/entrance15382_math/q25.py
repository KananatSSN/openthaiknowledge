"""ข้อ 25 — e³ˣ = 3eˣ gives e²ˣ = 3 and x = ln √3.

``check`` halves for x."""
from math import exp, log

PARAMS = {'k': 3}
ANSWER = 0.5493061443340549
VARIANTS = [{'k': 2}, {'k': 5}]


def solve(k=3):
    return log(k) / (k - 1)


def check(k=3):
    lo, hi = 0.0, 5.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if exp(k * x) < k * exp(x) else (lo, x)
    return lo
