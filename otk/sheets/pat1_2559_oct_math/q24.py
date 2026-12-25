"""ข้อ 24 — 72 − 15 − |b⃗|² = 32 gives |b⃗|² = 25; |a⃗ − 2b⃗|² = 36 − 60 + 100 = 76.

``check`` puts a⃗ on the x axis and bisects for the height of b⃗."""
import math

PARAMS = {'ab': 15, 'a': 6, 'mix': 32}
ANSWER = math.sqrt(76)
VARIANTS = [{'mix': 20}, {'ab': -6, 'mix': 50}, {'a': 4, 'ab': 8, 'mix': 8}]


def solve(ab, a, mix):
    b2 = 2 * a * a - ab - mix
    return math.sqrt(a * a - 4 * ab + 4 * b2)


def check(ab, a, mix):
    x = ab / a
    f = lambda y: (2 * a + x) * (a - x) - y * y          # (2a⃗ + b⃗)·(a⃗ − b⃗) with b⃗ = (x, y)
    lo, hi = 0.0, 1e3
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if f(y) > mix else (lo, y)
    return math.hypot(a - 2 * x, 2 * lo)
