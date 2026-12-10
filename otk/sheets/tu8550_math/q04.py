"""ข้อ 4 — the inscribed angle 75° makes arc AC 150°, so the tangents from B meet at 30°; with BA = BC = 6 the area is ½·36·sin 30° = 9.

The answer is the area. The tangents are BA and BC, as the figure shows. ``check`` builds the circle and tangents in coordinates."""

PARAMS = {'bc': 6, 'adc': 75.0}
ANSWER = 9.0
VARIANTS = [{'bc': 8}, {'adc': 60.0}, {'bc': 4, 'adc': 45.0}]
TOL = 1e-6
NOTE = "The printed 'AC and BC are tangents' is read as BA and BC (AC is a chord in the figure)."


def solve(bc=6, adc=75.0):
    import math
    b = math.radians(180 - 2 * adc)
    return 0.5 * bc * bc * math.sin(b)


def check(bc=6, adc=75.0):
    import math
    arc = math.radians(2 * adc)
    A = (math.cos(arc / 2), math.sin(arc / 2))
    C = (math.cos(-arc / 2), math.sin(-arc / 2))
    B = (1 / math.cos(arc / 2), 0.0)
    k = bc / math.dist(B, C)
    return abs((A[0] - B[0]) * (C[1] - B[1]) - (C[0] - B[0]) * (A[1] - B[1])) / 2 * k * k
