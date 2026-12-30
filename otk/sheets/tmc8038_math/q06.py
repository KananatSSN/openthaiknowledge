"""ข้อ 6 — ∠AGB = 90° − 58° = 32° = ∠GBC (AE parallel to BC). ∠EDF = 180° − 2 · 50° = 80°, so ∠DCB = ∠CDE = 100° and the difference is 68°.

``check`` uses coordinates; oab and fed are the two angles."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'oab': 58, 'fed': 50}
ANSWER = 68
TOL = 1e-6
VARIANTS = [{'oab': 60, 'fed': 48}]


def solve(oab=58, fed=50):
    return 2 * fed - (90 - oab)


def check(oab=58, fed=50):
    # O(0, 0), A(−1, 0), G(1, 0); B below the line, D(1.5, 0), E(2.5, 0), F above
    turn = radians(180 + (180 - 2 * oab))
    b = (cos(turn), sin(turn))
    f = (1.5 + cos(radians(180 - 2 * fed)), sin(radians(180 - 2 * fed)))
    k = b[1] / f[1]
    c = (1.5 + k * (f[0] - 1.5), b[1])                      # on the line FD, as low as B

    def angle(p, v, q):
        d = abs(degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0])))
        return min(d, 360 - d)
    return angle((1.5, 0.0), c, b) - angle((1.0, 0.0), b, c)

