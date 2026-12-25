"""ข้อ 12 — 2 − x − x² = (1 − x)(x + 2) > 0 gives the domain (−2, 1).

The quadratic under the root is c − bx − x². The answer is the two ends. ``check`` scans for values that can be computed."""
import math

PARAMS = {'c': 2, 'b': 1}
ANSWER = (-2, 1)
TOL = 1e-7
VARIANTS = [{'c': 6}, {'c': 3, 'b': 2}, {'c': 5, 'b': -4}]


def solve(c, b):
    r = math.sqrt(b * b + 4 * c)
    return (-b - r) / 2, (-b + r) / 2


def check(c, b):
    def defined(x):
        try:
            return ((x - 1) / math.sqrt(c - b * x - x * x)) is not None
        except (ValueError, ZeroDivisionError):
            return False
    xs = [-20 + k / 50 + 0.0007 for k in range(2000)]
    ends = []
    for p, q in zip(xs, xs[1:]):
        if defined(p) != defined(q):
            left = defined(p)
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if defined(m) == left else (p, m)
            ends.append(p)
    return tuple(ends)
