"""ข้อ 29 — 1 − 3|1 − 3x| = ±x gives |1 − 3x| = (1 ∓ x)/3, and then x = 1/5, 1/4, 2/5, 1/2. The sum is 1.35.

f(x) = |1 − kx|. ``check`` scans the printed equation."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = Fraction(27, 20)
TOL = 1e-7
VARIANTS = [{'k': 4}, {'k': 5}, {'k': Fraction(5, 2)}]


def solve(k):
    f = lambda x: abs(1 - k * x)
    roots = set()
    for s in (1, -1):
        for t in (1, -1):
            x = Fraction(k - s) / (k * k + t)            # k − k²x = s + tx
            if f(f(x)) == x:
                roots.add(x)
    return sum(roots)


def check(k):
    f = lambda x: abs(1 - k * x)
    g = lambda x: f(f(x)) - x
    xs = [-1.00037 + j / 5000 for j in range(15000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(50):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
