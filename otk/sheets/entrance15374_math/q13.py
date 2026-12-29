"""ข้อ 13 — R_f = [0, ∞) and D_g = [−√32, √32], so the whole numbers are 0, 1, …, 5.

``check`` tests each whole number: it needs an x with f(x) = n, and g(n) real."""
from math import isqrt

PARAMS = {'k': 32}
ANSWER = 6
VARIANTS = [{'k': 20}, {'k': 49}]


def solve(k=32):
    return isqrt(k) + 1


def check(k=32):
    def reached(n):                     # √(1 − x) = n needs n ≥ 0; then x = 1 − n²
        x = 1 - n * n
        return (1 - x) ** 0.5 == n
    return sum(reached(n) and k - n * n >= 0 for n in range(-k, k + 1))
