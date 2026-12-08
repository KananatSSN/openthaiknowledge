"""ข้อ 1 — สมการเอกพันธ์ (x² + 3xy + y²) dx − x² dy = 0, y(x₀) = y₀ (x₀ = 1, y₀ = 0).

With v = y/x: x v′ = (1 + v)², so −1/(1 + v) = ln x − K and y = x(1/(K − ln x) − 1),
K = 1/(1 + y₀/x₀) + ln x₀. The sheet's y = x ln x/(1 − ln x) is K = 1; the answer is K.

``check`` integrates y′ = (x² + 3xy + y²)/x² with RK4 to x₁ and recovers K from y(x₁).
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"x0": 1.0, "y0": 0.0}
ANSWER = 1.0
VARIANTS = [{"y0": 0.5}, {"x0": 2.0, "y0": 1.0}, {"y0": -0.5}]
TOL = 1e-8


def solve(x0=1.0, y0=0.0):
    return 1 / (1 + y0 / x0) + math.log(x0)


def check(x0=1.0, y0=0.0):
    x1 = x0 * 1.3
    y1 = rk4(lambda x, s: [(x * x + 3 * x * s[0] + s[0] ** 2) / (x * x)], x0, [y0], x1)[0]
    return math.log(x1) + 1 / (1 + y1 / x1)
