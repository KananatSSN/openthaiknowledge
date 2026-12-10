"""ข้อ 24 — BCD is isosceles with apex 74°, so its base angles are 53°; ABC and CDE are isosceles with apex 127°, so ∠A = ∠E = 26.5° and
∠ACE = 127°. O lies across AE from C, and ∠AOE = 360° − 2·127° = 106°.

The answer is ∠AOE for apex angle θ. ``check`` builds the points and the circumcentre."""

PARAMS = {'theta': 74.0}
ANSWER = 106.0
VARIANTS = [{'theta': 60.0}, {'theta': 90.0}, {'theta': 40.0}]
TOL = 1e-9


def solve(theta=74.0):
    base = (180 - theta) / 2
    a = (180 - (180 - base)) / 2
    acE = 180 - 2 * a
    return 360 - 2 * acE if acE > 90 else 2 * acE


def check(theta=74.0):
    import math
    L = 1.0
    h = L * math.cos(math.radians(theta / 2))
    w = L * math.sin(math.radians(theta / 2))
    A, E = (-w - L, 0.0), (w + L, 0.0)
    # circumcentre on the axis x = 0: |O - A| = |O - C|
    oy = (A[0] ** 2 - h * h) / (-2 * h)
    ang = lambda P: math.atan2(P[1] - oy, P[0])
    v = math.degrees(abs(ang(A) - ang(E)))
    return min(v, 360 - v)
