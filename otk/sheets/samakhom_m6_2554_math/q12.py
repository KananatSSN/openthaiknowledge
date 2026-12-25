"""ข้อ 12 — adj(adj X) = (det X)³X for 5 × 5, so 6³AB = 108CD and 2⁵·6 = 4 det D: det D = 48.

``a``, ``b``, ``c`` and ``k`` are the 2, 3, 4 and 108. ``check`` uses diagonal matrices."""
from fractions import Fraction
from math import prod

PARAMS = {'a': 2, 'b': 3, 'c': 4, 'k': 108}
ANSWER = 48
VARIANTS = [{'k': 216}, {'c': 1}, {'a': 1, 'b': -1}]


def solve(a, b, c, k):
    x = a * b
    return Fraction(x ** 3, k) ** 5 * x / c


def check(a, b, c, k):
    adj = lambda X: [prod(X[:i] + X[i + 1:]) for i in range(5)]
    A, B, C = [a, 1, 1, 1, 1], [1, 1, b, 1, 1], [1, c, 1, 1, 1]
    left = adj(adj([p * q for p, q in zip(A, B)]))
    return prod(Fraction(v, k * w) for v, w in zip(left, C))
