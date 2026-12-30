"""ข้อ 142 — f = (√5/3)x³ + 10 and 2√5·a = 6√5 give a = 3, b = 9√5 + 10.

``check`` adds up the slope from 0 to a; r is the 6 in 6√5."""
from math import sqrt

PARAMS = {'r': 6}
ANSWER = 9 * 5 ** 0.5 + 10
VARIANTS = [{'r': 12}]


def solve(r=6):
    return sqrt(5) * (r / 2) ** 3 / 3 + 10


def check(r=6):
    def slope(x):
        return sqrt(5) * x * x
    a = next(k / 2 for k in range(1, 100) if abs((slope(k / 2 + 0.001) - slope(k / 2 - 0.001)) / 0.002 - r * sqrt(5)) < 1e-6)
    n = 100
    # Simpson's rule
    return 10 + a / n / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * slope(a * i / n) for i in range(n + 1))
