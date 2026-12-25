"""ข้อ 27 — log₉ 4 = log₃ 2 = L < 1 and the right base is L², so x² + 2x > 2(16 − x): x < −8 or x > 4.

The exponents are x² + bx and k − x. The answer is the two ends. ``check`` scans the logarithms of both sides."""
import math

PARAMS = {'b': 2, 'k': 16}
ANSWER = (-8, 4)
TOL = 1e-7
VARIANTS = [{'k': 6}, {'b': -1}, {'b': 5, 'k': 9}]


def solve(b, k):
    r = math.sqrt((b + 2) ** 2 + 8 * k)
    return (-(b + 2) - r) / 2, (-(b + 2) + r) / 2


def check(b, k):
    left, right = math.log(4) / math.log(9), 2 ** (2 * math.log2(math.log(2) / math.log(3)))
    g = lambda x: (k - x) * math.log(right) - (x * x + b * x) * math.log(left)
    xs = [-30 + j / 50 + 0.0007 for j in range(3000)]
    ends = []
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(70):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            ends.append(p)
    assert len(ends) == 2 and g(-29) > 0 > g(sum(ends) / 2)
    return tuple(ends)
