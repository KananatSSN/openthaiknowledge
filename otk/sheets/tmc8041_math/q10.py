"""ข้อ 10 — The bases differ, so the powers do not join; the value ≈ 3.96 equals none of the four options.

``check`` compares the values; same = True puts the base √6 in both factors."""
from math import sqrt

PARAMS = {'same': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'same': True}]


def solve(same=False):
    return '(√6)^(√2 + √3)' if same else 'ไม่มี'


def check(same=False):
    p, q, r = sqrt(2), sqrt(3), sqrt(6)
    value = r ** q * r ** p if same else p ** q * q ** p
    options = {'1': 1, '(√6)^(√6)': r ** r, '(√6)^(√2 + √3)': r ** (p + q), '(√2 + √3)^(√6)': (p + q) ** r}
    return ', '.join(k for k, v in options.items() if abs(v / value - 1) < 1e-9) or 'ไม่มี'
