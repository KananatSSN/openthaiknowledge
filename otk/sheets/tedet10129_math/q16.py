"""ข้อ 16 — 432 − 354 over 26 places.

``check`` lays the strips one by one; w is the whole length."""
from fractions import Fraction

PARAMS = {'w': 354}
ANSWER = 3
VARIANTS = [{'w': 328}]


def solve(w=354):
    return Fraction(27 * 16 - w, 26)


def check(w=354):
    for x in range(16):
        end = 16
        for _ in range(26):
            end = end - x + 16
        if end == w:
            return x
    return None

