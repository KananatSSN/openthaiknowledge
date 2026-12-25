"""ข้อ 43 — with A = 2ˣ − 4 and B = 4ˣ − 2 the equation is (A + B)³ = A³ + B³, 3AB(A + B) = 0: x = 2, x = ½, or
4ˣ + 2ˣ = 6, x = 1. The sum is 3.5.

4 and 2 are p and q. ``check`` scans the printed equation."""
import math

PARAMS = {'p': 4, 'q': 2}
ANSWER = 3.5
TOL = 1e-6
VARIANTS = [{'p': 8, 'q': 4}, {'p': 2, 'q': 10}, {'p': 16, 'q': 4}]


def solve(p, q):
    return math.log2(p) + math.log(q, 4) + math.log2((-1 + math.sqrt(1 + 4 * (p + q))) / 2)


def check(p, q):
    g = lambda x: (4 ** x + 2 ** x - p - q) ** 3 - (2 ** x - p) ** 3 - (4 ** x - q) ** 3
    xs = [-3 + k / 200 + 0.0007 for k in range(1800)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            roots.append(a)
    return sum(roots) if len(roots) == 3 else None
