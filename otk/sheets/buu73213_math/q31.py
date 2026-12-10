"""ข้อ 31 — dV/dt = kV, V(0) = V₀ = 500, V(T) = V₀e^g (T = 10, g = 2): k = g/T, V(t) = V₀e^{gt/T}; V(3T) = 500e⁶.

The answer is V at t = 30. ``check`` uses only the growth factor over each 10-day span: V(30) = V(10)³/V₀² (exponential growth
multiplies by the same factor over equal spans), with the span count from the times.
"""

import math

PARAMS = {"v0": 500.0, "g": 2.0, "T": 10.0, "t": 30.0}
ANSWER = 500 * math.e ** 6
VARIANTS = [{"t": 20.0}, {"g": 1.0}, {"v0": 100.0, "T": 5.0}]
TOL = 1e-10


def solve(v0=500.0, g=2.0, T=10.0, t=30.0):
    return v0 * math.exp(g * t / T)


def check(v0=500.0, g=2.0, T=10.0, t=30.0):
    factor = v0 * math.exp(g) / v0
    spans = t / T
    return v0 * factor ** spans
