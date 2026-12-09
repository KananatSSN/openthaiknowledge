"""ข้อ 24 — y′ − ky = sin t, y(0) = 0 (k = 3): Y = 1/((s − k)(s² + 1)), y = (e^{kt} − cos t − k sin t)/(k² + 1) = (e³ᵗ − cos t − 3 sin t)/10.

The answer is y at t = 0.5, 1, 1.5. ``check`` integrates the IVP by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"k": 3.0}
TS = (0.5, 1.0, 1.5)
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=3.0):
    return tuple((math.exp(k * t) - math.cos(t) - k * math.sin(t)) / (k * k + 1) for t in TS)


def check(k=3.0):
    return tuple(trajectory(lambda t, s: [k * s[0] + math.sin(t)], 0.0, [0.0], TS, 2000))


ANSWER = solve()
