"""ข้อ 20 — 200 points buy 12 prizes, so 150 points buy 9, which is 3 fewer (option 3).

The answer is the prizes for a points minus the prizes for b points, at the same rate. ``check`` finds the prizes per point by search and counts both."""

from fractions import Fraction

PARAMS = {'pts': 200, 'prizes': 12, 'other': 150}
ANSWER = 3
VARIANTS = [{'other': 100}, {'prizes': 16}, {'pts': 300, 'prizes': 15, 'other': 240}]


def solve(pts=200, prizes=12, other=150):
    v = prizes - Fraction(prizes * other, pts)
    return int(v) if v.denominator == 1 else float(v)


def check(pts=200, prizes=12, other=150):
    for k in range(0, prizes * 100 + 1):
        if k * pts == prizes * other * 100:
            return prizes - (k // 100 if k % 100 == 0 else k / 100)
    return None
