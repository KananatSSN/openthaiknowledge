"""ข้อ 32 — 2u + v = (7, −7) and u + 2v = (5, −2): cos = 7/√58, about 23.2°, not 30°.

``check`` measures each claim from the coordinates."""
from math import acos, atan2, degrees, hypot, sqrt

PARAMS = {'deg': 30}
ANSWER = '1'
VARIANTS = [{'deg': degrees(acos(7 / sqrt(58)))}]


def solve(deg=30):
    return '1' if abs(deg - degrees(acos(49 / (7 * sqrt(2) * sqrt(29))))) > 1e-9 else 'ไม่มี'


def check(deg=30):
    u, v = (3, -4), (1, 1)

    def add(a, b):
        return a * u[0] + b * v[0], a * u[1] + b * v[1]
    p, q, r, s = add(2, 1), add(1, 2), add(1, -2), add(1, 1)
    t = (abs(degrees(abs(atan2(p[1], p[0]) - atan2(q[1], q[0]))) - deg) < 1e-6, r[0] * 6 + r[1] == 0,
         abs(s[0] / hypot(*s) - 4 / 5) + abs(s[1] / hypot(*s) + 3 / 5) < 1e-9, hypot(*add(1, -1)) >= hypot(*s))
    return ', '.join(str(i) for i, x in enumerate(t, 1) if not x) or 'ไม่มี'
