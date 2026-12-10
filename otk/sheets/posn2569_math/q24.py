"""ข้อ 24 — the base angles of BCD are 53°, so ∠ABC = ∠CDE = 127° and ∠ACB = ∠DCE = 26.5°; ∠ACE = 127° and the central angle is
360° − 254° = 106°.

The answer is ∠AOE for ∠BCD = α. ``check`` builds the points and the circumcentre."""

PARAMS = {'alpha': 74}
ANSWER = 106
VARIANTS = [{'alpha': 60}, {'alpha': 90}, {'alpha': 40}]
TOL = 1e-9


def solve(alpha=74):
    return 180 - alpha


def check(alpha=74):
    import math
    h = math.radians(alpha) / 2
    B, D = (-math.sin(h), 0.0), (math.sin(h), 0.0)
    C = (0.0, math.cos(h))
    A, E = (B[0] - 1, 0.0), (D[0] + 1, 0.0)
    # circumcentre of A, C, E lies on x = 0
    y = (C[1] ** 2 - A[0] ** 2) / (2 * C[1])
    Oc = (0.0, y)
    u = (A[0] - Oc[0], A[1] - Oc[1])
    w = (E[0] - Oc[0], E[1] - Oc[1])
    v = math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
