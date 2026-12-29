"""ข้อ 16 — f″ = f + x f′ = (1 + x²) f, so f″(−2) = 5 · 3 = 15.

``check`` differentiates the solution f = 3e^((x² − 4)/2) numerically."""
from math import exp

PARAMS = {'v': 3}
ANSWER = 15
VARIANTS = [{'v': 4}]
TOL = 1e-4


def solve(v=3):
    return (1 + (-2) ** 2) * v


def check(v=3):
    def f(x):
        return v * exp((x * x - 4) / 2)
    h = 1e-4
    return (f(-2 + h) - 2 * f(-2) + f(-2 - h)) / h ** 2
