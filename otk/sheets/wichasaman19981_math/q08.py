"""ข้อ 8 — 2 log₂ x = log₂(x + 1) + 1 means x² = 2(x + 1); only x = 1 + √3 is positive.

g(x) = 2 log₄(x + 1) + k. ``check`` bisects f − g."""
import math

PARAMS = {'k': 1}
ANSWER = 1 + math.sqrt(3)
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 0}]


def solve(k=1):
    t = 2 ** k                                   # x² − tx − t = 0
    return (t + math.sqrt(t * t + 4 * t)) / 2


def check(k=1):
    lo, hi = 1e-6, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        below = 2 * math.log2(mid) < 2 * math.log(mid + 1, 4) + k
        lo, hi = (mid, hi) if below else (lo, mid)
    return (lo + hi) / 2
