"""ข้อ 15 — x must be more than 2, and then 2√(x + 1) ≥ x − 2 gives x ≤ 8: A = (2, 8].

``check`` tests eighths."""
from math import sqrt

PARAMS = {'k': 2}                               # 4/(x − 2) ≥ k/√(x + 1)
ANSWER = '2'
VARIANTS = [{'k': 1}]


def solve(k=2):
    b, c = 4 + 16 / k ** 2, 4 - 16 / k ** 2     # x² − bx + c ≤ 0
    return '2' if (b + sqrt(b * b - 4 * c)) / 2 <= 10 else '4'


def check(k=2):
    A = [x for x in (j / 8 for j in range(-7, 800)) if x != 2 and 4 / (x - 2) >= k / sqrt(x + 1)]
    if not A:
        return '1'
    return '2' if all(-2 < x <= 10 for x in A) else '3' if len(A) == 797 - 14 else '4'
