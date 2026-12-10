"""ข้อ 14 — the tetrahedron under x + 2y + 3z = 6 in the first octant: ∫₀⁶∫₀^{(6−x)/2}(6 − x − 2y)/3 dy dx = 6 (= 6·3·2/6).

The paper asks for the integral only; the answer records its value 6. ``solve`` uses the tetrahedron formula abc/6 for the
intercepts; ``check`` integrates the double integral by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"d": 6.0}
ANSWER = 6.0
VARIANTS = [{"d": 1.0}, {"d": 3.0}, {"d": 12.0}]
TOL = 1e-9
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(d=6.0):
    return d * (d / 2) * (d / 3) / 6


def check(d=6.0):
    return gauss(lambda x: gauss(lambda y: (d - x - 2 * y) / 3, 0.0, (d - x) / 2), 0.0, d)
