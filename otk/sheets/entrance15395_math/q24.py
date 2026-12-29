"""ข้อ 24 — 1 tends to 1/√(1 + 0) = 1, so it converges; (rⁿ − 1)/(r − 1) grows; the ratio −1/10 converges.

``check`` compares terms and partial sums far out."""
from math import sqrt

PARAMS = {'q': -0.1}
ANSWER = '(2), (3)'
VARIANTS = [{'q': -10}]


def solve(q=-0.1):
    return '(2), (3)' if abs(q) < 1 else '(2)'


def check(q=-0.1):
    def settles(f, a, b):
        return abs(f(a) - f(b)) < 1e-3
    t = (not settles(lambda n: sqrt(n + 1) / sqrt(n + 1 + sqrt(n + 1)), 10 ** 8, 10 ** 9),
         all(not settles(lambda n, r=r: (1 - r ** n) / (1 - r), 5000, 6000) for r in (1.01, 1.1)),
         settles(lambda n: sum(q ** k for k in range(1, n)), 60, 61))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
