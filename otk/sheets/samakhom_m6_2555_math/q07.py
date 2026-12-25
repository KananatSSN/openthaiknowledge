"""ข้อ 7 — A² − 2A + I = 3I, so det(A − I)² = 9 and |det(A − I)| = 3.

In general A² = 2A + (k − 1)I with ``k`` = 3. ``check`` uses matrices of that kind."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 3
VARIANTS = [{'k': 2}, {'k': 7}, {'k': 10}]


def solve(k):
    return abs(k)


def check(k):
    out = set()
    for p in range(-3, 4):
        for q in (1, 2, -5):
            a, b, c, d = 1 + p, q, Fraction(k - p * p, q), 1 - p
            square = (a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d)
            assert square == (2 * a + k - 1, 2 * b, 2 * c, 2 * d + k - 1)
            out.add(abs((a - 1) * (d - 1) - b * c))
    return out.pop() if len(out) == 1 else None
