"""ข้อ 6 — (s + 2)(s + 3) = 2s² gives s² − 5s − 6 = 0.

``check`` tries the lengths; p is the 2 cm."""
from math import sqrt

PARAMS = {'p': 2}
ANSWER = 6
VARIANTS = [{'p': 10}]


def solve(p=2):
    return (p + 3 + sqrt((p + 3) ** 2 + 12 * p)) / 2


def check(p=2):
    return next(s for s in range(1, 200) if (s + p) * (s + 3) == 2 * s * s)

