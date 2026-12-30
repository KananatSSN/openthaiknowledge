"""ข้อ 58 — The two numbers leave the same remainder: 3 · C(100, 2) = 14,850.

``check`` counts the pairs; N is the largest number."""
from math import comb

PARAMS = {'N': 300}
ANSWER = 14850
VARIANTS = [{'N': 100}]


def solve(N=300):
    return sum(comb((N + r) // 3, 2) for r in range(3))


def check(N=300):
    return sum((b - a) % 3 == 0 for a in range(1, N + 1) for b in range(a + 1, N + 1))
