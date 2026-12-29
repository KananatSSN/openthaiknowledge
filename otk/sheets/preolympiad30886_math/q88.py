"""ข้อ 88 — 28² − (22/7)·14² = 784 − 616 = 168.

π = 22/7 is assumed, as the whole-number options intend. ``check`` works with one quarter."""
from fractions import Fraction

PARAMS = {'r': 14}
ANSWER = 168
VARIANTS = [{'r': 7}, {'r': 21}, {'r': 28}]


def solve(r=14):
    return 4 * r * r - Fraction(22, 7) * r * r


def check(r=14):
    corner = r * r - 11 * r * r / 14
    return 4 * corner
