"""ข้อ 24 — 2 log₃(1 + log₂ a) = 2, so a = 4; then 2^(2x − 4) = 32.

``check`` tries a, then halves of whole numbers for x."""
from math import log

PARAMS = {'c': 4}
ANSWER = 4.5
VARIANTS = [{'c': 36}, {'c': 100}]


def solve(c=4):
    return (4 + log(16 + 12 + c) / log(2)) / 2


def check(c=4):
    a = next(k / 4 for k in range(5, 400) if abs(2 * log(1 + log(k / 4) / log(2)) / log(3) - 2) < 1e-9)
    return next(k / 2 for k in range(0, 60) if abs(2 ** (k - a) - (a * a + 3 * a + c)) < 1e-9)
