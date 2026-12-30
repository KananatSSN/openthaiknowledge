"""ข้อ 14 — The roots are √(x − 100) + 10 and √(x − 25) + 5, so √(x − 100) = √(x − 25): no solution.

``check`` counts sign changes for x ≥ 100; r is the right side."""
from math import sqrt

PARAMS = {'r': 5}
ANSWER = 0
VARIANTS = [{'r': 0}]


def solve(r=5):
    # √(x − 25) − √(x − 100) = 5 − r, which falls from √75 towards 0
    return 1 if 0 < 5 - r <= sqrt(75) else 0


def check(r=5):
    def g(x):
        return sqrt(x + 20 * sqrt(x - 100)) - sqrt(x + 10 * sqrt(x - 25)) - r
    v = [g(100 + (k + 0.3) ** 2 / 100) for k in range(4000)]
    return sum(a * b < 0 for a, b in zip(v, v[1:]))
