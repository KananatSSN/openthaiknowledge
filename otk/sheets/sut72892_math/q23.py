"""ข้อ 23 — S₂₄ = 12(2a₁ + 23d) = 12(−19.8 + 25.3) = 66. ``check`` sums the listed terms."""

from ._seq import arithmetic

PARAMS = {"A": 0.0, "B": 11.0}
ANSWER = 66.0
VARIANTS = [{"A": 1.0}, {"B": 21.0}, {"A": -5.0, "B": 5.0}]


def solve(A=0.0, B=11.0):
    d = (B - A) / 10
    a1 = A - 9 * d
    return 12 * (2 * a1 + 23 * d)


def check(A=0.0, B=11.0):
    return sum(arithmetic(10, A, 20, B)[:24])
