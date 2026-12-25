"""ข้อ 24 — the quadratic in x has the discriminant 4(k² + 8k), negative for −8 < k < 0: (−8, 0).

``p`` and ``q`` are the 1 and 3. The answer is the two ends. ``check`` finds the values of the fraction."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 3}
ANSWER = (-8, 0)
VARIANTS = [{'p': 2, 'q': 5}, {'p': 1, 'q': 2}, {'p': 0, 'q': 4}]


def solve(p, q):
    return Fraction(-4 * (1 + p) * (1 + q), (q - p) ** 2), 0


def check(p, q):
    f = lambda x: (x - 1) ** 2 / ((x + p) * (x + q))
    lo, hi = -q + 1e-9, -p - 1e-9                         # between the poles the values are negative and have a top
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if f(a) < f(b) else (lo, b)
    outside = [f(k / 8) for k in range(-4000, 4001) if (k / 8 + p) * (k / 8 + q) > 1e-9]
    return f(lo), min(outside)
