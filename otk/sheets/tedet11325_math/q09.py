"""ข้อ 9 — 3 · 6² − 3 · 3 · 2².

``check`` takes the part of the area; r is the radius 6."""
from fractions import Fraction

PARAMS = {'r': 6}
ANSWER = 72
VARIANTS = [{'r': 9}]


def solve(r=6):
    s = r // 3
    return 3 * r * r - 3 * 3 * s * s


def check(r=6):
    return 3 * r * r * (1 - 3 * Fraction(1, 3) ** 2)

