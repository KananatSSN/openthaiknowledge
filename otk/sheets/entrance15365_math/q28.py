"""ข้อ 28 — the top piece is a(√x + 2)² → 16a = 1 and 16 − b = 1, so f(1/16 + 15/16) = f(1) = 1 − 15.

``check`` takes values close to 4."""
from math import sqrt

PARAMS = {'mid': 1}
ANSWER = -14
TOL = 1e-6
VARIANTS = [{'mid': 2}, {'mid': 4}]


def solve(mid=1):
    b = 16 - mid
    return (mid / 16 + b / 16) ** 2 - b


def check(mid=1):
    x = 4 + 1e-8
    a = mid / ((x - 4) * (sqrt(x) + 2) / (sqrt(x) - 2))
    b = (4 - 1e-9) ** 2 - mid
    at = a + b / 16
    assert at < 4
    return at * at - b
