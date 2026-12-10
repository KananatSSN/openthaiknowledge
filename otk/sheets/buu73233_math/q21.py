"""ข้อ 21 — G inside x² + y² = R² (R = 3), above y + z = 1, below z = h (h = 5): in cylindrical coordinates
∫₀^{2π}∫₀^R∫_{1 − r sin θ}^{h} r cos θ · r dz dr dθ. Its value is 0 (cos θ and cos θ sin θ integrate to 0 over a full turn).

The paper asks for the bounds only; the answer records (r upper limit, ∭x dV, volume) = (3, 0, (h − 1)πR²) = (3, 0, 36π).
``check`` integrates in Cartesian coordinates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 3.0, "h": 5.0}
ANSWER = (3.0, 0.0, 36 * math.pi)
VARIANTS = [{"R": 1.0}, {"h": 8.0}, {"R": 2.0, "h": 4.0}]
TOL = 1e-6
NOTE = "The paper asks for the bounds only; recorded as the radius limit, the value of the integral and the volume."


def solve(R=3.0, h=5.0):
    return (R, 0.0, (h - 1) * math.pi * R * R)


def check(R=3.0, h=5.0):
    def strip(g):
        def row(x):
            w = math.sqrt(R * R - x * x)
            return gauss(lambda y: g(x, y), -w, w, 64)

        # x = R sin u removes the square-root endpoints
        return gauss(lambda u: row(R * math.sin(u)) * R * math.cos(u), -math.pi / 2, math.pi / 2, 64)

    return (R, strip(lambda x, y: x * (h - (1 - y))), strip(lambda x, y: h - (1 - y)))
