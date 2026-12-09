"""ข้อ 6.3 (digest 20) — ∫₋₂⁰∫_{−y}^{y+4} f dx dy: the triangle (0, 0), (4, 0), (2, −2); in polar coordinates −π/4 ≤ θ ≤ 0 and
0 ≤ r ≤ 4/(cos θ − sin θ) (the side x − y = 4).

The answer records the θ-limits and the values of ∬1 dA (= 4) and ∬x dA (= 8) in polar form. ``solve`` integrates in polar
coordinates, ``check`` in the original Cartesian order (Gauss quadrature).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 4.0}
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": 1.0}]
TOL = 1e-10
NOTE = "The paper asks for the polar form only; recorded as the θ-limits and the values of two test integrals."


def solve(c=4.0):
    def polar(g):
        return gauss(lambda t: gauss(lambda r: g(r * math.cos(t), r * math.sin(t)) * r, 0.0, c / (math.cos(t) - math.sin(t))),
                     -math.pi / 4, 0.0)

    return (-math.pi / 4, 0.0, polar(lambda x, y: 1.0), polar(lambda x, y: x))


def check(c=4.0):
    def cart(g):
        return gauss(lambda y: gauss(lambda x: g(x, y), -y, y + c), -c / 2, 0.0)

    return (-math.pi / 4, 0.0, cart(lambda x, y: 1.0), cart(lambda x, y: x))


ANSWER = solve()
