"""ข้อ 13 — the inner logarithm is 1/3, so the root is 2^(−1/3) and x² − 3x + 2 = 0.

``check`` tests tenths in the printed equation."""
from math import log

PARAMS = {'b': 3, 'c': 4}                       # x² − bx + c
ANSWER = 3
VARIANTS = [{'b': 5, 'c': 8}, {'b': 6, 'c': 7}]


def solve(b=3, c=4):
    assert b * b > 4 * (c - 2)
    return b


def check(b=3, c=4):
    out = 0
    for k in range(-100, 101):
        x = k / 10
        q = x * x - b * x + c
        if q > 0:
            inner = log(q ** (-1 / 3)) / log(0.5)
            if inner > 0:
                mid = log(inner) / log(1 / 3)
                if mid > 0 and abs(log(mid) / log(0.25)) < 1e-9:
                    out += x
    return out
