"""ข้อ 55 — The mean is 5 and 50/10 = variance + 4, so the deviation is 1 and the coefficient 1/5 = 20%.

``check`` builds ten numbers with mean 5; q is the first sum."""
from math import sqrt

PARAMS = {'q': 50}
ANSWER = 20
VARIANTS = [{'q': 130}]


def solve(q=50):
    return 100 * sqrt(q / 10 - 4) / 5


def check(q=50):
    shape = (-3, -2, -1, -1, 0, 0, 1, 1, 2, 3)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if sum((5 + s * d - 3) ** 2 for d in shape) < q else (lo, s)
    return 100 * sqrt(sum((lo * d) ** 2 for d in shape) / 10) / 5
