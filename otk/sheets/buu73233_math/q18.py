"""ข้อ 18 — ∫₋₂⁰∫_{−√(4 − y²)}⁰ √(x² + y²) dx dy: the third-quadrant quarter disc of radius R = 2; in polar coordinates
∫_π^{3π/2}∫₀^R r·r dr dθ = (π/2)(R³/3) = 4π/3.

The answer is 4π/3. ``check`` integrates in Cartesian coordinates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0}
ANSWER = 4 * math.pi / 3
VARIANTS = [{"R": 1.0}, {"R": 3.0}, {"R": 0.5}]
TOL = 1e-7


def solve(R=2.0):
    return math.pi / 2 * R ** 3 / 3


def check(R=2.0):
    def row(y):
        return gauss(lambda x: math.hypot(x, y), -math.sqrt(R * R - y * y), 0.0, 64)

    # y = −R sin u removes the square-root endpoint at y = −R
    return gauss(lambda u: row(-R * math.sin(u)) * R * math.cos(u), 0.0, math.pi / 2, 64)
