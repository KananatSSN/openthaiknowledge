"""ข้อ 21 — count pairs with x² + y² < 25: x = 1, 2 allow y ≤ 4 (4 each), x = 3 allows 3, x = 4 allows 2: 13 of 100.

S = {1, …, N}, bound R2. ``check`` lists all pairs."""
import math
from fractions import Fraction

PARAMS = {'N': 10, 'R2': 25}
ANSWER = Fraction(13, 100)
VARIANTS = [{'N': 5, 'R2': 30}, {'R2': 50}, {'N': 3, 'R2': 100}]


def solve(N=10, R2=25):
    total = 0
    for x in range(1, N + 1):
        rest = R2 - 1 - x * x
        if rest >= 1:
            total += min(N, math.isqrt(rest))
    return Fraction(total, N * N)


def check(N=10, R2=25):
    return Fraction(sum(1 for x in range(1, N + 1) for y in range(1, N + 1) if x * x + y * y < R2), N * N)
