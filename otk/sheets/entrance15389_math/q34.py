"""ข้อ 34 — C(6, 3) · C(9, 5) · C(7, 3).

``check`` picks the mixed group first."""
from math import comb

PARAMS = {'w': 6, 'm': 9}
ANSWER = 88200
VARIANTS = [{'w': 5}, {'m': 8}]


def solve(w=6, m=9):
    return comb(w, 3) * comb(m, 5) * comb(w + m - 8, 3)


def check(w=6, m=9):
    return sum(comb(w, k) * comb(m, 3 - k) * comb(w - k, 3) * comb(m - 3 + k, 5) for k in range(4))
