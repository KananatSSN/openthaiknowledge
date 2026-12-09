"""ข้อ 32 — the line through (c, 0) and (0, b) makes angle θ with the major axis where tan θ = b/c, so e = c/a = c/√(b² + c²) = cos 15°
= (√6 + √2)/4.

The answer is e. ``check`` builds the ellipse with c = 1 and measures the foci."""

PARAMS = {'theta': 15.0}
ANSWER = (6 ** 0.5 + 2 ** 0.5) / 4
VARIANTS = [{'theta': 30.0}, {'theta': 45.0}, {'theta': 60.0}]
TOL = 1e-12


def solve(theta=15.0):
    import math
    return math.cos(math.radians(theta))


def check(theta=15.0):
    import math
    c = 1.0
    b = c * math.tan(math.radians(theta))
    a = math.hypot(b, c)                             # an end of the minor axis is a from each focus
    assert abs(math.dist((0, b), (c, 0)) + math.dist((0, b), (-c, 0)) - 2 * a) < 1e-12
    return 2 * c / (2 * a)
