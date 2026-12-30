"""ข้อ 20 — √n is rational only for squares, and 50² = 2500 is the last one up to 2563: 50.

``check`` tests every number; N is 2563."""
from math import isqrt

PARAMS = {'N': 2563}
ANSWER = 50
VARIANTS = [{'N': 1000}]


def solve(N=2563):
    return isqrt(N)


def check(N=2563):
    squares = {k * k for k in range(1, N + 1)}
    return sum(n in squares for n in range(1, N + 1))
