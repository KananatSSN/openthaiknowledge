"""ข้อ 36 — a = 0 gives b² + b − 2 = 0, b = 1 or −2; a + b = −3 gives b − a = b − 2, a = 2, b = −5.
The greatest a⁴ + b⁴ is 16 + 625 = 641.

The 3 is ``k``. ``check`` follows each branch of the first equation and scans the second for roots in b."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 641
TOL = 1e-6
VARIANTS = [{'k': 1}, {'k': 2}, {'k': 4}]


def solve(k):
    b = Fraction(2 - 4 * k, 5 - k)                       # on a + b = −k: 2(2b + k) = (1 − k)(2 − b)
    return max(1, 16, (-k - b) ** 4 + b ** 4)


def check(k):
    best = None
    for a_of in (lambda b: 0.0, lambda b: -k - b):
        g = lambda b: 2 * (b - a_of(b)) - (a_of(b) + b + 1) * (2 - b)
        xs = [-60 + j / 50 + 0.0007 for j in range(6000)]
        for p, q in zip(xs, xs[1:]):
            if g(p) * g(q) < 0:
                for _ in range(70):
                    m = (p + q) / 2
                    p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
                value = a_of(p) ** 4 + p ** 4
                best = value if best is None else max(best, value)
    return best
