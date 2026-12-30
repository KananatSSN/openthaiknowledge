"""ข้อ 13 — With t = log₂ 5: (5 + t)(1 + t) − t(6 + t) = 5.

``check`` evaluates it; p is the 160, and the base 320 is 2p."""
from math import log, log10

PARAMS = {'p': 160}
ANSWER = 5
VARIANTS = [{'p': 640}]


def solve(p=160):
    # p = 5 · 2ᵏ: (k + t)(1 + t) − t(k + 1 + t) = k
    k = 0
    while p % 2 == 0:
        p //= 2
        k += 1
    return k


def check(p=160):
    return round(log(p, 2) / log10(2) - log(5, 2) / log(2, 2 * p), 9)
