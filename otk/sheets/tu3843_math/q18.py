"""ข้อ 18 — the two absentees score 0: 23.5(n − 2) = 22.5n gives n = 47, and raising the mean to 26 needs 3.5 × 47 = 164.5 points.

The answer is the extra points. Means are in tenths. ``check`` tries class sizes."""

from fractions import Fraction

PARAMS = {'m1': 235, 'm2': 225, 'absent': 2, 'target': 260}
ANSWER = 164.5
VARIANTS = [{'target': 250}, {'m1': 240, 'm2': 225, 'absent': 2}, {'absent': 1, 'm1': 230, 'm2': 225}]


def solve(m1=235, m2=225, absent=2, target=260):
    n = Fraction(m1 * absent, m1 - m2)
    v = n * Fraction(target - m2, 10)
    return float(v) if v.denominator != 1 else int(v)


def check(m1=235, m2=225, absent=2, target=260):
    n = next(n for n in range(absent + 1, 10 ** 5) if m1 * (n - absent) == m2 * n)
    v = (target - m2) / 10 * n
    return int(v) if v == int(v) else v
