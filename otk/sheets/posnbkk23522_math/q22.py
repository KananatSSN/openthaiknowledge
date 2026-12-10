"""ข้อ 22 — D lies on the perpendicular bisector of AC, so BD's run along AC is AC/2 while BD = AC: cos∠AEB = 1/2 and ∠AEB = 60°.

The answer is ∠AEB for BD = AC/k (the paper has k = 1). ``check`` builds the quadrilateral in coordinates."""

PARAMS = {'k': 1.0}
ANSWER = 60.0
VARIANTS = [{'k': 1.2}, {'k': 0.8}, {'k': 1.5}]
TOL = 1e-9


def solve(k=1.0):
    import math
    return math.degrees(math.acos(k / 2))


def check(k=1.0):
    import math
    c = 2.0
    b = 0.3 * c
    bd = c / k
    h = math.sqrt(bd * bd - (c / 2) ** 2) - b      # D = (c/2, h)
    B, D = (0.0, -b), (c / 2, h)
    t = b / (h + b)
    E = (B[0] + t * (D[0] - B[0]), 0.0)
    ea, eb = (-E[0], 0.0), (B[0] - E[0], B[1])
    cosv = (ea[0] * eb[0] + ea[1] * eb[1]) / (math.hypot(*ea) * math.hypot(*eb))
    return math.degrees(math.acos(cosv))
