"""ข้อ 21–23 — ลำดับเลขคณิต a_i = A, a_j = B (i = 10, A = 0; j = 20, B = 11): d = 1.1. ข้อ 21: a₂₅ + a₁₅ = 2a₂₀ = 22.

``solve`` uses a_m + a_n = 2a₁ + (m + n − 2)d; ``check`` lists the terms.
"""

from ._seq import arithmetic

PARAMS = {"A": 0.0, "B": 11.0}
ANSWER = 22.0
VARIANTS = [{"A": 1.0}, {"B": 21.0}, {"A": -5.0, "B": 5.0}]


def solve(A=0.0, B=11.0):
    d = (B - A) / 10
    a1 = A - 9 * d
    return 2 * a1 + 38 * d


def check(A=0.0, B=11.0):
    a = arithmetic(10, A, 20, B)
    return a[24] + a[14]
