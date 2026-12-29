"""ข้อ 20 — r² = 6/2 = 3, so a₁₀ = 2 · r⁸ = 2 · 81 = 162.

``check`` multiplies term by term."""
import math

PARAMS = {'second': 2, 'fourth': 6, 'n': 10}
ANSWER = 162
VARIANTS = [{'fourth': 8}, {'n': 6}, {'second': 3, 'fourth': 15, 'n': 8}]


def solve(second=2, fourth=6, n=10):
    return second * (fourth / second) ** ((n - 2) / 2)


def check(second=2, fourth=6, n=10):
    r = math.sqrt(fourth / second)
    term = second / r
    for _ in range(n - 1):
        term *= r
    return term
