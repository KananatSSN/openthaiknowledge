"""ข้อ 31 — for x > −2: |x − 1| < 1, so (0, 2) and a + b = 2.

In general the right side is ``m``(x + 2). ``check`` tests tenths."""
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = 2
VARIANTS = [{'m': 4}, {'m': 6}, {'m': 2}]


def solve(m):
    return max(-2, 1 - m) + 1 + m


def check(m):
    step = Fraction(1, 10)
    X = [x for x in (k * step for k in range(-100, 101)) if abs(x * x + x - 2) < m * (x + 2)]
    assert len(X) == (X[-1] - X[0]) / step + 1
    return X[0] + X[-1]
