"""ข้อ 28 — mq + n = pn + q is needed, i.e. n(1 − p) − q(1 − m) = 0; with m = 2, n = 3, p = 3 this gives q = 6.

``check`` looks for the q that makes f(g(x)) = g(f(x)), and finds no x for other q."""
from fractions import Fraction

PARAMS = {'m': 2, 'n': 3, 'p': 3}
ANSWER = 6
VARIANTS = [{'p': 4}]


def solve(m=2, n=3, p=3):
    return Fraction(n * (1 - p), 1 - m)


def check(m=2, n=3, p=3):
    def gap(q, x):
        return (m * (p * x + q) + n) - (p * (m * x + n) + q)
    hits = [q for q in range(-50, 51) if any(gap(q, x) == 0 for x in range(-5, 6))]
    assert len(hits) == 1 and all(gap(hits[0], x) == 0 for x in range(-5, 6))
    return hits[0]
