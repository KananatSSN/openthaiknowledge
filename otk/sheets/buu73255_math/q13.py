"""ข้อ 13 — L⁻¹{(s + p)/(s² + 2s + q)} (p = 2, q = 5) = e^{−t}(cos 2t + (1/2) sin 2t), by completing the square
(shared ``inverse_laplace_quadratic``).

The answer is f at t = 0.5, 1, 2.5, 4. ``check`` inverts by the Talbot contour.
"""

import math

from otk.sheets._shared.calculus import inverse_laplace_quadratic

from ._lap import talbot

PARAMS = {"p": 2.0, "q": 5.0}
T = (0.5, 1.0, 2.5, 4.0)
ANSWER = tuple(math.exp(-t) * (math.cos(2 * t) + 0.5 * math.sin(2 * t)) for t in T)
VARIANTS = [{"p": 0.0}, {"q": 10.0}, {"p": -1.0, "q": 2.0}]
TOL = 1e-6


def solve(p=2.0, q=5.0):
    lam, omega, c, s = inverse_laplace_quadratic(1.0, p, 2.0, q)
    return tuple(math.exp(lam * t) * (c * math.cos(omega * t) + s * math.sin(omega * t)) for t in T)


def check(p=2.0, q=5.0):
    return tuple(talbot(lambda s: (s + p) / (s * s + 2 * s + q), t) for t in T)
