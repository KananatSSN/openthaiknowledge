"""ข้อ 3 — g₁ + g₂ เมื่อสลับ ∫₀^{m√c} ∫_{y/m}^{√c} … dx dy เป็น dy dx (m = 2, c = ln 3).

Reversed, 0 ≤ x ≤ √c and 0 ≤ y ≤ m x, so g₁ + g₂ = m x = 2x — not among the printed
options ("ไม่มีข้อใดถูกต้อง"). The answer is the coefficient m of x.

``check`` scans the region at a fixed x and divides the sum of the y-extremes by x.
"""

import math

PARAMS = {"m": 2.0, "c": math.log(3)}
ANSWER = 2.0
VARIANTS = [{"m": 3.0}, {"c": 1.0}, {"m": 0.5, "c": 2.0}]
TOL = 1e-3


def solve(m=2.0, c=math.log(3)):
    return m


def check(m=2.0, c=math.log(3)):
    x = 0.6 * math.sqrt(c)
    steps = 20000
    top = m * math.sqrt(c)
    ys = [top * (k + 0.5) / steps for k in range(steps)]
    inside = [y for y in ys if y / m <= x <= math.sqrt(c)]
    return round((min(inside) + max(inside)) / x, 3)
