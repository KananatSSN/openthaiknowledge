"""ข้อ 34 — 4 sin²A + 8 sin A − 5 = 0 gives sin A = 1/2; a = c/2 and a + c = 30 give c = 20.
a sin A + b sin B = (a² + b²)/c = c = 20.

The equation is 2 cos 2A − 8 sin A + k = 0. ``check`` bisects it for A and builds the triangle."""
import math

PARAMS = {'k': 3, 'total': 30}
ANSWER = 20
VARIANTS = [{'total': 12}, {'k': 1}, {'k': 5, 'total': 7}]


def solve(k, total):
    s = (-2 + math.sqrt(6 + k)) / 2
    return total / (1 + s)


def check(k, total):
    g = lambda A: 2 * math.cos(2 * A) - 8 * math.sin(A) + k
    lo, hi = 0.0, math.pi / 2
    assert g(lo) > 0 > g(hi)
    for _ in range(100):
        A = (lo + hi) / 2
        lo, hi = (A, hi) if g(A) > 0 else (lo, A)
    a, b, c = math.sin(lo), math.cos(lo), 1.0
    k = total / (a + c)
    B = math.pi / 2 - lo
    return k * (a * math.sin(lo) + b * math.sin(B))
