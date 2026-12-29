"""ข้อ 30 — x² − 64 = 36 gives x = 10.

``check`` halves for x in the logarithms."""
from math import log

PARAMS = {'a': 8}
ANSWER = 11.25
VARIANTS = [{'a': 0}, {'a': 2.5}]


def solve(a=8):
    return (36 + a * a) ** 0.5 + 1.25


def check(a=8):
    lo, hi = a + 1e-9, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log(x - a) + log(x + a) < 2 * log(6) else (lo, x)
    return lo + 1.25
