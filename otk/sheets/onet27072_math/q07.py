"""ข้อ 7 — The base has the sides 12, 5 and 13, so 12 · 5/2 · 14 = 420.

``check`` searches the missing side; h is the 14."""
from math import sqrt

PARAMS = {'h': 14}
ANSWER = 420
VARIANTS = [{'h': 10}]


def solve(h=14):
    return 12 * sqrt(13 ** 2 - 12 ** 2) / 2 * h


def check(h=14):
    x = next(k for k in range(1, 13) if k * k + 144 == 169)
    s = (12 + x + 13) / 2
    return (s * (s - 12) * (s - x) * (s - 13)) ** 0.5 * h

