"""ข้อ 20 — G under 2x + y + z = 6 in the first octant: ∫₀³∫₀^{6−2x}∫₀^{6−2x−y} f dz dy dx (intercepts 3, 6, 6).

The paper asks for the bounds only; the answer records (x upper limit, y upper limit at x = 0 and its slope, volume) =
(3, (6, −2), 18). ``check`` finds the intercepts by bisection and the volume by nested Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0, "d": 6.0}
ANSWER = (3.0, (6.0, -2.0), 18.0)
VARIANTS = [{"a": 1.0}, {"d": 3.0}, {"a": 3.0, "d": 12.0}]
TOL = 1e-8
NOTE = "The paper asks for the bounds only; recorded as the limits and the volume they give."


def solve(a=2.0, d=6.0):
    return (d / a, (d, -a), d ** 3 / (6 * a))


def check(a=2.0, d=6.0):
    def plane(x, y):
        return d - a * x - y

    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if plane(mid, 0.0) > 0 else (lo, mid)
    x_end = (lo + hi) / 2
    vol = gauss(lambda x: gauss(lambda y: plane(x, y), 0.0, plane(x, 0.0)), 0.0, x_end)
    return (x_end, (plane(0.0, 0.0), plane(1.0, 0.0) - plane(0.0, 0.0)), vol)
