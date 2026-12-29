"""ข้อ 11 — R_s = [0, 5] and D_r = [4, ∞), so R_s − D_r = [0, 4) holds 0, 1, 2, 3.

``check`` tests whole numbers: y in R_s needs an x with 25 − |x| = y²."""
from math import isqrt

PARAMS = {'p': 4, 'q': 25}
ANSWER = 4
VARIANTS = [{'p': 2}, {'p': 9, 'q': 50}]


def solve(p=4, q=25):
    return min(p, isqrt(q) + 1)


def check(p=4, q=25):
    def reached(y):
        return any(q - abs(x) >= 0 and (q - abs(x)) ** 0.5 == y for x in range(-q, q + 1))
    return sum(reached(n) and n - p < 0 for n in range(-q, q + 1))
