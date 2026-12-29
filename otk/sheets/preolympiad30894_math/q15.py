"""ข้อ 15 — With t = √(x² − 3x + 21): t² − 10 = 3t, t = 5, so x² − 3x − 4 = 0 and the sum is 3.

The 3x on both sides is px. ``check`` finds every real root by scanning for sign changes."""
import math

PARAMS = {'p': 3}
ANSWER = 3
VARIANTS = [{'p': 5}, {'p': -4}, {'p': 0}]


def solve(p=3):
    t = (3 + math.sqrt(9 + 40)) / 2
    assert p * p - 4 * (21 - t * t) > 0
    return p


def check(p=3):
    def f(x):
        return x * x + 11 - p * x - 3 * math.sqrt(x * x - p * x + 21)

    roots, step = [], 0.0137
    for i in range(-3000, 3000):
        a, b = i * step, (i + 1) * step
        if f(a) * f(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
            roots.append(a)
    return sum(roots)
