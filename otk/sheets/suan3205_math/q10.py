"""ข้อ 10 — through C draw a parallel: ∠BCD = 45 + 15 = 60°.

The answer is ∠BCD. ``check`` builds the zig-zag in coordinates."""

PARAMS = {'abc': 45.0, 'cde': 15.0}
ANSWER = 60.0
VARIANTS = [{'abc': 30.0}, {'cde': 25.0}, {'abc': 50.0, 'cde': 40.0}]
TOL = 1e-9
NOTE = 'The zig-zag is read as the transcript describes it: B and D on opposite sides of C.'


def solve(abc=45.0, cde=15.0):
    return abc + cde


def check(abc=45.0, cde=15.0):
    import math
    B = (0.0, 5.0)
    C = (B[0] + 3 * math.cos(math.radians(-abc)), B[1] + 3 * math.sin(math.radians(-abc)))
    D = (C[0] - 3 * math.cos(math.radians(cde)), C[1] - 3 * math.sin(math.radians(cde)))
    u, w = (B[0] - C[0], B[1] - C[1]), (D[0] - C[0], D[1] - C[1])
    return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
