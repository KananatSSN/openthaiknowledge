"""ข้อ 30 — with F⃗ = BF: the sum is 1 + AB·AC + BC·BF, and AB·AC = (1 + 33 − 36)/2 = −1, so BC·BF = 2 = 6·½·cos θ: 2/3.

``v`` is the 2 on the right. ``check`` puts the triangle in the plane and turns EF by bisection."""
import math
from fractions import Fraction

PARAMS = {'v': 2}
ANSWER = Fraction(2, 3)
VARIANTS = [{'v': 0}, {'v': -1}, {'v': 1}]


def solve(v):
    return (v - 1 + Fraction(36 - 1 - 33, 2)) / Fraction(3)


def check(v):
    C = (6.0, 0.0)
    x = (1 + 36 - 33) / 12                                # |A| = 1 and |A − C| = √33, with B = (0, 0)
    A = (x, math.sqrt(1 - x * x))
    dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
    out = lambda P: (P[0] - A[0], P[1] - A[1])

    def total(t):
        F, E = (math.cos(t) / 2, math.sin(t) / 2), (-math.cos(t) / 2, -math.sin(t) / 2)
        return dot(out((0, 0)), out(E)) + dot(out(C), out(F))
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if total(t) > v else (lo, t)
    return math.cos(lo)
