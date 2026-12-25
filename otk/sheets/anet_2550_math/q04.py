"""ข้อ 4 — y² = −(x + 2)/(x + 3) needs −3 < x ≤ −2, so Dᵣ − Dₛ = [−4, −3] ∪ (−2, 4], which holds [−1, 2].

``r2`` and ``k`` are the 16 and 2. The answer lists the intervals inside Dᵣ − Dₛ. ``check`` tests eighths."""
import math
from fractions import Fraction

PARAMS = {'r2': 16, 'k': 2}
ANSWER = (4,)
VARIANTS = [{'k': 4}, {'k': Fraction(5, 2)}, {'r2': 1}]
INTERVALS = ((-4, -1), (-3, 0), (-2, 1), (-1, 2))


def solve(r2, k):
    r = math.isqrt(r2)
    lo, hi = min(-3, -k), max(-3, -k)                     # Dₛ, without the end −3
    out = []
    for i, (a, b) in enumerate(INTERVALS, 1):
        meets = b > lo and a < hi or (a <= -k <= b)
        if -r <= a and b <= r and not meets:
            out.append(i)
    return tuple(out)


def check(r2, k):
    def inside(x):
        # x·y² + x + 3y² + k = 0
        in_s = x != -3 and -(x + k) / (x + 3) >= 0
        return x * x <= r2 and not in_s
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if all(inside(Fraction(n, 8)) for n in range(8 * a, 8 * b + 1)))
