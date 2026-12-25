"""ข้อ 3 — x = (√(1 + x) + 1)(√(1 + x) − 1); cancelling the positive factor leaves x² + x < 12, so −1 ≤ x < 3 ⊂ (−2, 4).

The constant 13 is k + 1. The answer is the pair of ends of the solution set. ``check`` scans the inequality as
printed and bisects the end it finds."""
import math

PARAMS = {'k': 12}
ANSWER = (-1, 3)
TOL = 1e-7
VARIANTS = [{'k': 2}, {'k': 6}, {'k': 20}, {'k': 5}]


def solve(k):
    return -1, (-1 + math.sqrt(1 + 4 * k)) / 2


def check(k):
    def holds(x):
        s = math.sqrt(1 + x)
        return (s + 1) * (s + x * x + x - (k + 1)) < x
    xs = [-1 + i / 100 + 0.0003 for i in range(2000)]
    assert holds(-1)
    flips = [(a, b) for a, b in zip(xs, xs[1:]) if holds(a) != holds(b)]
    assert len(flips) == 1
    lo, hi = flips[0]
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if holds(mid) else (lo, mid)
    return -1, lo
