"""ข้อ 22 — 119² + 120² = 169².

``check`` works out the arctangent."""
from math import atan, hypot, sin

PARAMS = {'p': 120, 'q': 119}
ANSWER = 120 / 169
VARIANTS = [{'p': 5, 'q': 12}]


def solve(p=120, q=119):
    return p / hypot(p, q)


def check(p=120, q=119):
    return sin(atan(p / q))
