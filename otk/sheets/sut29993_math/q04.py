"""ข้อ 4 — lim_{h→0} ((t + h)ⁿ − tⁿ)/h = n tⁿ⁻¹ (n = 3): 3t². The answer is (coefficient, power) = (3, 2).

``check`` evaluates the difference quotient at small h for two values of t and reads off the power and coefficient.
"""

import math

PARAMS = {"n": 3}
ANSWER = (3.0, 2.0)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 4}]
TOL = 1e-5


def solve(n=3):
    return (float(n), float(n - 1))


def check(n=3):
    def q(t, h=1e-7):
        return ((t + h) ** n - (t - h) ** n) / (2 * h)

    power = math.log(q(2.0) / q(1.0)) / math.log(2)
    return (q(1.0), power)
