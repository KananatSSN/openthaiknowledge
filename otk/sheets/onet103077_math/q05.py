"""ข้อ 5 — 1200 · 70 % = 840, and 840 − 200 = 640.

``check`` works with exact fractions; p is the 1200."""
from fractions import Fraction

PARAMS = {'p': 1200}
ANSWER = 640
VARIANTS = [{'p': 1500}]


def solve(p=1200):
    return p * 70 // 100 - 200


def check(p=1200):
    return p - Fraction(30, 100) * p - 200

