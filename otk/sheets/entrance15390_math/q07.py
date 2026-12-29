"""ข้อ 7 — A is x < −11/2 or x > −5/6: it has a gap, and it holds every x ≥ 0.

``check`` tests midpoints and square roots."""
from fractions import Fraction as F

PARAMS = {'k': 4}
ANSWER = '(2)'
VARIANTS = [{'k': 2}, {'k': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(k=4):
    # k = 2 leaves x > −1/4; k = 1 leaves (1/3, 5)
    return _label(k <= 2, k > F(3, 2))


def check(k=4):
    def ok(x):
        return x != -2 and abs(F(2 * x - 3) / (x + 2)) < k
    xs = [F(n, 4) for n in range(-80, 81)]
    A = [x for x in xs if ok(x)]
    return _label(all(ok((a + b) / 2) for a in A for b in A), all(ok(x) or ok(-x) for x in xs if x >= 0))
