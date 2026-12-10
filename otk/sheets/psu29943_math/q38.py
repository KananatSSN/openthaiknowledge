"""ข้อ 38 — C₂ has diameter OE, so ∠ODE = 90° and OD = R cos 70°. A chord AB = 2·OD = 2R sin 20° subtends 20° at E on the circle.

The answer is ∠AEB. ``solve`` uses the chord-angle relation; ``check`` places a chord of that length and measures from a point on the
far arc."""

PARAMS = {'doe': 70.0}
ANSWER = 20.0
VARIANTS = [{'doe': 60.0}, {'doe': 50.0}, {'doe': 80.0}]
TOL = 1e-9


def solve(doe=70.0):
    return 90 - doe


def check(doe=70.0):
    import math
    R = 1.0
    chord = 2 * R * math.cos(math.radians(doe))
    half = math.asin(chord / (2 * R))
    A = (math.sin(half), math.cos(half))
    B = (-math.sin(half), math.cos(half))
    E = (0.1, -math.sqrt(1 - 0.01))
    u, v = (A[0] - E[0], A[1] - E[1]), (B[0] - E[0], B[1] - E[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
