"""ข้อ 26 — 5θ runs over [0, 15π]; sin = 3/4 twice in each of the 8 upper half-turns, so 16 solutions.

a sin kθ = c on [0, Tπ] with 0 < c < a. ``check`` counts sign changes on a fine grid."""
import math

PARAMS = {'a': 4, 'c': 3, 'k': 5, 'T': 3}
ANSWER = 16
VARIANTS = [{'k': 4}, {'c': 1, 'T': 2}, {'a': 7, 'k': 3, 'T': 5}]


def solve(a=4, c=3, k=5, T=3):
    return 2 * ((k * T + 1) // 2)                # upper half-turns in [0, kTπ]


def check(a=4, c=3, k=5, T=3):
    n = 40_000
    signs = [a * math.sin(k * T * math.pi * i / n) > c for i in range(n + 1)]
    return sum(p != q for p, q in zip(signs, signs[1:]))
