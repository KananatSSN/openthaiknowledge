"""ข้อ 15 — R inside x² + y² = c (c = 2) and right of x = y²: they meet at (1, ±1); area = ∫₋₁¹∫_{y²}^{√(2 − y²)} dx dy
= 1 + π/2 − 2/3 = 1/3 + π/2.

The paper asks for the bounds only; the answer records (y-limits, area) = ((−1, 1), 1/3 + π/2). ``solve`` integrates in closed
form; ``check`` integrates in the other order (x outside) by Gauss quadrature,
after substitutions that remove the square-root endpoints.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 2.0}
ANSWER = ((-1.0, 1.0), 1 / 3 + math.pi / 2)
VARIANTS = [{"c": 6.0}, {"c": 12.0}, {"c": 0.75}]
TOL = 1e-9
NOTE = "The paper asks for the bounds only; recorded as the y-limits and the area they give."


def solve(c=2.0):
    x1 = (-1 + math.sqrt(1 + 4 * c)) / 2          # x² + x = c at the meeting point (y² = x)
    y1 = math.sqrt(x1)
    circle = y1 * math.sqrt(c - y1 * y1) + c * math.asin(y1 / math.sqrt(c))
    return ((-y1, y1), circle - 2 * y1 ** 3 / 3)


def check(c=2.0):
    lo, hi = 0.0, c
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid + mid * mid < c else (lo, mid)
    x1 = (lo + hi) / 2
    # x = s² on the parabola part and x = √c sin u on the circle part keep both integrands smooth
    para = gauss(lambda s: 2 * s * 2 * s, 0.0, math.sqrt(x1), 64)
    circ = gauss(lambda u: 2 * c * math.cos(u) ** 2, math.asin(x1 / math.sqrt(c)), math.pi / 2, 64)
    area = para + circ
    return ((-math.sqrt(x1), math.sqrt(x1)), area)
