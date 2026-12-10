"""ข้อ 11 — over the four tests A leads by 10 − 10 + 20 + 20 = 40 marks, so the averages differ by 10.

The answer is the difference of the averages. ``check`` builds B's scores from A's."""

from fractions import Fraction

PARAMS = {'diffs': (10, -10, 20, 20)}
ANSWER = 10
VARIANTS = [{'diffs': (10, -10, 20, 40)}, {'diffs': (5, 5, 5, 5)}, {'diffs': (0, -10, 30, 20)}]


def solve(diffs=(10, -10, 20, 20)):
    v = Fraction(sum(diffs), len(diffs))
    return int(v) if v.denominator == 1 else float(v)


def check(diffs=(10, -10, 20, 20)):
    a = [78] * len(diffs)
    b = [x - d for x, d in zip(a, diffs)]
    v = abs(sum(a) - sum(b)) / len(a)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
