"""ข้อ 8 — |u|² − 3u·v + 2|v|² = 0 with |u|² = 2|v|² gives cos θ = 4/(3√2) = 2√2/3.

``k`` is the 2 in |u|² = 2|v|². The answer is cos θ. ``check`` turns v by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 2 * math.sqrt(2) / 3
VARIANTS = [{'k': 3}, {'k': Fraction(3, 2)}, {'k': Fraction(5, 2)}]


def solve(k):
    return (k + 2) / (3 * math.sqrt(k))


def check(k):
    u = (math.sqrt(k), 0.0)

    def dot(t):
        v = (math.cos(t), math.sin(t))
        p, q = (u[0] - v[0], u[1] - v[1]), (u[0] - 2 * v[0], u[1] - 2 * v[1])
        return p[0] * q[0] + p[1] * q[1]
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if dot(t) < 0 else (lo, t)
    return math.cos(lo)
