"""ข้อ 16 — log₃ x = 2 or 3, so x is 9 or 27, and 9, 12, …, 27 are seven numbers.

``check`` finds the two solutions among whole numbers."""
from math import log

PARAMS = {'p': 6, 's': 5}
ANSWER = 7
VARIANTS = [{'p': 3, 's': 4}, {'p': 4, 's': 5}]


def solve(p=6, s=5):
    r = round((s * s - 4 * p) ** 0.5)
    a, b = 3 ** ((s - r) // 2), 3 ** ((s + r) // 2)
    return b // 3 - (a - 1) // 3


def check(p=6, s=5):
    a, b = (x for x in range(2, 1000) if abs(log(x) / log(3) + p * log(3) / log(x) - s) < 1e-9)
    return sum(x % 3 == 0 for x in range(a, b + 1))
