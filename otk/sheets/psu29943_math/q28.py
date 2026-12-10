"""ข้อ 28 — MA = MB = MC puts C on the circle with diameter AB, so ∠ACB = 90°; O is the incentre, so ∠A = 2·25° = 50° and
∠B = 2·20° = 40°. In the isosceles triangle MBC, ∠MCB = ∠MBC = 40°, so ∠CMB = 100°.

The answer is ∠CMB. ``solve`` doubles the half-angles; ``check`` builds the triangle and measures."""

PARAMS = {'oam': 25.0, 'obm': 20.0}
ANSWER = 100.0
VARIANTS = [{'oam': 30.0, 'obm': 15.0}, {'oam': 10.0, 'obm': 35.0}, {'oam': 22.5, 'obm': 22.5}]
TOL = 1e-9
NOTE = 'The data are consistent only with O the incentre (∠A = 50°, ∠B = 40°, ∠C = 90°).'


def solve(oam=25.0, obm=20.0):
    assert abs(2 * oam + 2 * obm - 90) < 1e-9
    return 180 - 4 * obm


def check(oam=25.0, obm=20.0):
    import math
    B = 2 * obm
    Bp = (1.0, 0.0)
    a_ang = math.radians(2 * oam)
    # C where the rays from A and B meet
    tA, tB = math.tan(a_ang), math.tan(math.radians(B))
    x = tB / (tA + tB)
    C = (x, x * tA)
    M = (0.5, 0.0)
    u, v = (C[0] - M[0], C[1] - M[1]), (Bp[0] - M[0], Bp[1] - M[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))
