"""ข้อ 15 — 27 + 125 − 15.

``check`` joins piece by piece; v is the overlap."""
from fractions import Fraction

PARAMS = {'v': 3}
ANSWER = 137
VARIANTS = [{'v': 2}]


def solve(v=3):
    return Fraction(81, 3) + 5 * 25 - 5 * v


def check(v=3):
    end = 81 // 3
    for _ in range(5):
        end = end - v + 25
    return end

