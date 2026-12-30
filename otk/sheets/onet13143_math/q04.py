"""ข้อ 4 — With y = 4 − x² the seat is 4 − 3 = 1 high; the small leg y = 1 − x² is 2 wide. The paper does not give the equation: both legs are taken to have the shape y = h − x².

``check`` goes along the two curves; h is the 4."""
from math import sqrt

PARAMS = {'h': 4}
ANSWER = 2
TOL = 1e-09
VARIANTS = [{'h': 7}]


def solve(h=4):
    return 2 * sqrt(h - 3)


def check(h=4):
    seat = h - sqrt(3) ** 2
    low, high = 0, h
    for _ in range(80):
        x = (low + high) / 2
        low, high = (x, high) if seat - x * x > 0 else (low, x)
    return 2 * low

