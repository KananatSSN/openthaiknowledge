"""ข้อ 13 — 8 + √40 + √20 + √8 = (√5 + √2 + 1)² and 3 + √8 = (√2 + 1)², so the value is (√5)² = 5.

``check`` computes with floating numbers; p is the 5."""
from math import sqrt

PARAMS = {'p': 5}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'p': 7}]


def solve(p=5):
    return p


def check(p=5):
    return (sqrt(p + 3 + sqrt(8 * p) + sqrt(4 * p) + sqrt(8)) - sqrt(3 + sqrt(8))) ** 2

