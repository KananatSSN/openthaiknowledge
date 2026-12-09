"""ข้อ 12 — L⁻¹{a/s − (a/s)e^{−cs} + e^{−ds}} (a = 2, c = 3, d = 5) = a − a·u(t − c) + δ(t − d) = 2 − 2u(t − 3) + δ(t − 5).

The answer is (f at t = 1, 2.5, 3.5, 6 for the regular part, ((d, delta weight),)). ``check`` inverts each delayed term
by the Talbot contour and reads the delta weight off lim F(s) (``_lap.invert``).
"""

from ._lap import invert

PARAMS = {"a": 2.0, "c": 3.0, "d": 5.0}
ANSWER = ((2.0, 2.0, 0.0, 0.0), ((5.0, 1.0),))
VARIANTS = [{"a": -1.0}, {"c": 2.0}, {"d": 4.0, "c": 1.5}]
TOL = 1e-6
T = (1.0, 2.5, 3.5, 6.0)


def solve(a=2.0, c=3.0, d=5.0):
    return (tuple(a - (a if t >= c else 0.0) for t in T), ((d, 1.0),))


def check(a=2.0, c=3.0, d=5.0):
    return invert([(lambda s: a / s, 0.0), (lambda s: -a / s, c), (lambda s: 1.0 + 0 * s, d)], T)
