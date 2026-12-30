"""ข้อ 21 — 20 : (s/2) = (s + 100) : 1500 gives s² + 100s = 60000.

``check`` tries the lengths; w is the 1500."""
from math import sqrt

PARAMS = {'w': 1500}
ANSWER = 200
VARIANTS = [{'w': 500}]


def solve(w=1500):
    return sqrt(2500 + 40 * w) - 50


def check(w=1500):
    return next(s for s in range(1, 2000) if s * (20 + s + 80) == 2 * 20 * w)

