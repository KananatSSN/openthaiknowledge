"""ข้อ 22 — a₂₅ − a₁₅ = 10d = 11. ``check`` lists the terms."""

from ._seq import arithmetic

PARAMS = {"A": 0.0, "B": 11.0}
ANSWER = 11.0
VARIANTS = [{"A": 1.0}, {"B": 21.0}, {"A": -5.0, "B": 5.0}]


def solve(A=0.0, B=11.0):
    return 10 * (B - A) / 10


def check(A=0.0, B=11.0):
    a = arithmetic(10, A, 20, B)
    return a[24] - a[14]
