"""ข้อ 15 — cb = 1 − b from the limit and cb(1 + b) = 3/4: b = 1/2, c = 1, |c − 2b| = 0.

``check`` runs the sequence for trial values of b; r is a₃ − 1."""
from math import sqrt

PARAMS = {'r': 0.75}
ANSWER = 0
VARIANTS = [{'r': 0.64}]


def solve(r=0.75):
    b = sqrt(1 - r)
    return abs((1 - b) / b - 2 * b)


def check(r=0.75):
    lo, hi = 0.01, 0.95
    for _ in range(60):
        b = (lo + hi) / 2
        c = r / (b + b * b)
        a, p = 1, b
        for _ in range(800):
            a, p = a + c * p, p * b
        lo, hi = (b, hi) if a < 2 else (lo, b)
    return abs(r / (lo + lo * lo) - 2 * lo)
