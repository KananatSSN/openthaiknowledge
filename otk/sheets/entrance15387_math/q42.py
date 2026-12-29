"""ข้อ 42 — the best corner is (4/3, 2/3).

``check`` tries all sixths."""
from fractions import Fraction as F

PARAMS = {'p': (6, 1)}
ANSWER = F(26, 3)
VARIANTS = [{'p': (1, 6)}, {'p': (3, 1)}]


def solve(p=(6, 1)):
    return max(p[0] * x + p[1] * y for x, y in ((0, 0), (1, 0), (F(4, 3), F(2, 3)), (0, 2)))


def check(p=(6, 1)):
    return max(F(p[0] * i + p[1] * j, 6) for i in range(13) for j in range(13) if i + j <= 12 and 2 * i - j <= 12)
