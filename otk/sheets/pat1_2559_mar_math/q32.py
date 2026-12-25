"""ข้อ 32 — |t − 2| + |t − 3| = 1 exactly for 2 ≤ t ≤ 3, so 4 ≤ x − 1 ≤ 9: x = 5, …, 10, sum 45.

The equation is |√(x − s) − p| + |√(x − s) − q| = q − p. ``check`` tests whole numbers."""
import math

PARAMS = {'s': 1, 'p': 2, 'q': 3}
ANSWER = 45
VARIANTS = [{'s': 4}, {'q': 5}, {'s': -2, 'p': 3, 'q': 4}]


def solve(s, p, q):
    lo, hi = p * p + s, q * q + s
    return (lo + hi) * (hi - lo + 1) // 2


def check(s, p, q):
    return sum(x for x in range(s, s + 400)
               if abs(abs(math.sqrt(x - s) - p) + abs(math.sqrt(x - s) - q) - (q - p)) < 1e-9)
