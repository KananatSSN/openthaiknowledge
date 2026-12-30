"""ข้อ 17 — 5n/7 − 20 + n/2 − 16 = n gives n = 168.

``check`` tries every size of the school; g is the 16 girls."""
from fractions import Fraction

PARAMS = {'g': 16}
ANSWER = 100
VARIANTS = [{'g': 22}]


def solve(g=16):
    n = (20 + g) / (Fraction(5, 7) + Fraction(1, 2) - 1)
    return n * Fraction(5, 7) - 20


def check(g=16):
    for n in range(14, 2000, 14):
        boys, girls = n // 7 * 5 - 20, n // 2 - g
        if boys + girls == n and boys > 0:
            return boys
    return None

