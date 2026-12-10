"""ข้อ 6 — พื้นที่ของบริเวณในข้อ 5: ½(r₂² − r₁²)(θ₂ − θ₁) = ½·4·π/6 = π/3.

``check`` works in Cartesian form: in a frame turned to the sector's bisector it integrates the
sector's width across u with Gauss–Legendre, piecewise between the kinks.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"r1sq": 4 / 3, "r2sq": 16 / 3, "dtheta": math.pi / 6}
ANSWER = math.pi / 3
VARIANTS = [{"r1sq": 1.0}, {"r2sq": 9.0}, {"dtheta": math.pi / 4}]
TOL = 1e-6  # square-root endpoints limit Gauss–Legendre to ~3e-8


def solve(r1sq=4 / 3, r2sq=16 / 3, dtheta=math.pi / 6):
    return (r2sq - r1sq) * dtheta / 2


def check(r1sq=4 / 3, r2sq=16 / 3, dtheta=math.pi / 6):
    # u along the bisector, v across: |v| ≤ u tan(dθ/2) and r1 ≤ √(u² + v²) ≤ r2.
    t = math.tan(dtheta / 2)

    def width(u):
        lo = math.sqrt(max(r1sq - u * u, 0.0))
        hi = min(u * t, math.sqrt(max(r2sq - u * u, 0.0)))
        return 2 * max(hi - lo, 0.0) if lo < hi else 0.0

    # piecewise to keep Gauss accurate across the kinks
    c = math.cos(dtheta / 2)
    knots = sorted({math.sqrt(r1sq) * c, math.sqrt(r1sq), math.sqrt(r2sq) * c, math.sqrt(r2sq)})
    total = 0.0
    for a, b in zip(knots, knots[1:]):
        total += gauss2(lambda u, s: width(u), a, b, lambda u: 0.0, lambda u: 1.0, n=64)
    return total
