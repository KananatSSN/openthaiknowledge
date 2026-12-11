"""ข้อ 11 — log(x(x − 15)) ≤ 2 needs 0 < x(x − 15) ≤ 100: (x − 20)(x + 5) ≤ 0 with x < 0 or x > 15, so
x ∈ [−5, 0) ∪ (15, 20]: 5 + 5 = 10 integers.

0 < x(x − k) ≤ B. ``check`` tests integers in a wide window."""
import math

PARAMS = {'k': 15, 'B': 100}
ANSWER = 10
VARIANTS = [{'k': 3, 'B': 10}, {'k': 10, 'B': 1000}, {'k': 4, 'B': 100}]


def solve(k=15, B=100):
    disc = k * k + 4 * B
    r1, r2 = (k - math.sqrt(disc)) / 2, (k + math.sqrt(disc)) / 2
    left = range(math.ceil(r1 - 1e-12), 0)
    right = range(k + 1, math.floor(r2 + 1e-12) + 1)
    return len(left) + len(right)


def check(k=15, B=100):
    return sum(1 for x in range(-10 * (k + B), 10 * (k + B)) if 0 < x * (x - k) and math.log10(x * (x - k)) <= math.log10(B))
