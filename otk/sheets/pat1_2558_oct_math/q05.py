"""ข้อ 5 — cot(θ/2) = (1 + cos θ)/sin θ turns the equation into 2 sin θ(1 + cos θ) = 1 + 2 sin θ cos θ, so sin θ = ½:
(3/2)(4/3)/(1/2) = 4.

The value asked is (1 + m sin θ)sec² θ/cos 2θ. ``check`` scans the printed equation for θ."""
import math
from fractions import Fraction

PARAMS = {'m': 1}
ANSWER = 4
TOL = 1e-7
VARIANTS = [{'m': 2}, {'m': -1}, {'m': 5}]


def solve(m):
    s = Fraction(1, 2)
    return (1 + m * s) / (1 - s * s) / (1 - 2 * s * s)


def check(m):
    g = lambda t: 2 / math.tan(t / 2) - (1 + 1 / math.tan(t)) ** 2
    xs = [0.01 + k / 1000 for k in range(1560)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                c = (a + b) / 2
                a, b = (c, b) if g(c) * g(a) > 0 else (a, c)
            roots.append(a)
    assert len(roots) == 1
    t = roots[0]
    return (1 + m * math.sin(t)) / math.cos(t) ** 2 / math.cos(2 * t)
