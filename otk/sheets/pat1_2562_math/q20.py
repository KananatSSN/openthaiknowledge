"""ข้อ 20 — |z + 1| = |z + i| puts z on y = x; equal distances from 2 − i and −2 + 2i then give x = −3/2 and |2z|² = 18.

The two points are p and q. ``check`` bisects along y = x."""
import math
from fractions import Fraction

PARAMS = {'p': (2, -1), 'q': (-2, 2)}
ANSWER = 18
VARIANTS = [{'p': (3, 1)}, {'q': (0, 4)}, {'p': (5, 2), 'q': (1, -3)}]


def solve(p, q):
    # 2x(q₁ + q₂ − p₁ − p₂) = |q|² − |p|²
    x = Fraction(q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2, 2 * (q[0] + q[1] - p[0] - p[1]))
    return 8 * x * x


def check(p, q):
    gap = lambda x: math.dist((x, x), p) - math.dist((x, x), q)
    lo, hi = -100.0, 100.0
    assert gap(lo) * gap(hi) < 0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) * gap(lo) > 0 else (lo, m)
    z = complex(lo, lo)
    assert abs(abs(z + 1) - abs(z + 1j)) < 1e-9
    return abs(2 * z) ** 2
