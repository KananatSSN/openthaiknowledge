"""ข้อ 29 — the bases √3 and ∛3 give 2 log₃(x − 1) − 3 log₃(x − 1) = 1, so x − 1 = 1/3 and x = 4/3. B: 2x + 2√(x² − 1) = 4 gives x = 5/4.
3·(4/3)·(5/4) = 5.

The right sides are ``p`` and ``q``. ``check`` finds both roots by bisection."""
import math
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2}
ANSWER = 5
TOL = 1e-7
VARIANTS = [{'p': 2}, {'q': 3}, {'p': -1, 'q': 4}]


def solve(p, q):
    return 3 * (1 + Fraction(3) ** -p) * (Fraction(q * q, 4) + Fraction(1, q * q))


def check(p, q):
    def root(g, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) * g(lo) > 0 else (lo, m)
        return lo
    lg = lambda base, v: math.log(v) / math.log(base)
    a = root(lambda x: lg(3 ** 0.5, x - 1) - lg(3 ** (1 / 3), x - 1) - p, 1 + 1e-9, 1000.0)
    b = root(lambda x: math.sqrt(x + 1) + math.sqrt(x - 1) - q, 1.0, 1000.0)
    return 3 * a * b
