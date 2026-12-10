"""ข้อ 19 — on a circle of radius 1 km the runners are at angles 10 and 5 radians, 5 radians apart: the chord is √(2 − 2 cos 5) km
(option 3).

The answer is the distance. ``check`` uses coordinates."""

PARAMS = {'R': 1.0, 'd1': 10.0, 'd2': 5.0}
ANSWER = (2 - 2 * 0.28366218546322625) ** 0.5
VARIANTS = [{'d1': 7.0}, {'R': 2.0}, {'d2': 3.0}]
TOL = 1e-12


def solve(R=1.0, d1=10.0, d2=5.0):
    import math
    return R * math.sqrt(2 - 2 * math.cos((d1 - d2) / R))


def check(R=1.0, d1=10.0, d2=5.0):
    import math
    P = (R * math.cos(d1 / R), R * math.sin(d1 / R))
    Q = (R * math.cos(d2 / R), R * math.sin(d2 / R))
    return math.dist(P, Q)
