"""ข้อ 2 — A(2A + 1) − 1 = 104 gives A = 7, B = 8: (7/8 + 8/7) × 280 = 565.

The answer is the value. ``check`` tries every A."""

from fractions import Fraction

PARAMS = {'val': 104, 'k': 280}
ANSWER = 565
VARIANTS = [{'val': 77}, {'k': 56}, {'val': 170, 'k': 90}]


def solve(val=104, k=280):
    import math
    # 2A² + A − (val + 1) = 0
    A = (-1 + math.isqrt(1 + 8 * (val + 1))) // 4
    assert A * (2 * A + 1) == val + 1
    B = A + 1
    v = (Fraction(A, B) + Fraction(B, A)) * k
    return int(v) if v.denominator == 1 else float(v)


def check(val=104, k=280):
    for A in range(1, 1000):
        B = A + 1
        if A * (A + B) - 1 == val:
            v = (A / B + B / A) * k
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
