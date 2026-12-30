"""ข้อ 125 — A = 2B from the maximum, then √(9 − 4B) = 5 gives B = −4, A = −8: the sum is −12.

``check`` bisects for B with the continuity condition; c is the constant 5."""
from math import sqrt

PARAMS = {'c': 5}
ANSWER = -12
VARIANTS = [{'c': 7}]


def solve(c=5):
    # 9 − 4B = c²
    return 3 * (9 - c * c) / 4


def check(c=5):
    # the parabola part is c + B(x² + 2x), equal to c at −2
    def gap(B):
        A = 2 * B
        return sqrt(A * -2 + 9) - (B * 4 + A * -2 + c)
    lo, hi = -100.0, 0.0
    for _ in range(200):
        B = (lo + hi) / 2
        lo, hi = (B, hi) if gap(B) > 0 else (lo, B)
    A = 2 * lo
    assert all(lo * x * x + A * x + c < lo - A + c for x in (-1.2, -0.8))
    return round(A + lo, 9)
