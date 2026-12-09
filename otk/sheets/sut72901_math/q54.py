"""ข้อ 54 — อนุพันธ์ของ ln(xy) ที่ (√2, √2) ในทิศ √2 i − √2 j: ∇f = ⟨1/x, 1/y⟩, so ∇f • u/|u| = (1 − 1)/√2 = 0.

``check`` differentiates along the unit direction numerically.
"""

import math

PARAMS = {"p": (math.sqrt(2), math.sqrt(2)), "u": (math.sqrt(2), -math.sqrt(2))}
ANSWER = 0.0
VARIANTS = [{"p": (1.0, 2.0)}, {"u": (1.0, 0.0)}, {"p": (3.0, 0.5), "u": (3.0, 4.0)}]
TOL = 1e-7


def solve(p=(math.sqrt(2), math.sqrt(2)), u=(math.sqrt(2), -math.sqrt(2))):
    n = math.hypot(*u)
    return (u[0] / p[0] + u[1] / p[1]) / n


def check(p=(math.sqrt(2), math.sqrt(2)), u=(math.sqrt(2), -math.sqrt(2))):
    n = math.hypot(*u)
    h = 1e-5

    def f(x, y):
        return math.log(x * y)

    return round((f(p[0] + h * u[0] / n, p[1] + h * u[1] / n) - f(p[0] - h * u[0] / n, p[1] - h * u[1] / n)) / (2 * h), 9)
