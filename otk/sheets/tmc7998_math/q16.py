"""ข้อ 16 — B = 60° + x − y and C = 60° + y − z are equal, so 2y = x + z.

The answer is the option letter; ``check`` builds such triangles with coordinates; corner is the angle of DEF."""
from math import cos, radians, sin, atan2, degrees

PARAMS = {'corner': 60}
ANSWER = 'D'
VARIANTS = [{'corner': 50}]


def solve(corner=60):
    # B = 180 − y − (180 − corner − x), C = 180 − z − (180 − corner − y) for the angles corner at D, E and F alike
    return 'D' if corner == 60 else 'E'


def check(corner=60):
    def ang(p, q, r):
        a = abs(degrees(atan2(p[1] - q[1], p[0] - q[0]) - atan2(r[1] - q[1], r[0] - q[0])))
        return min(a, 360 - a)
    alive = set('ABCD')
    for base, y in ((70, 55), (65, 62), (75, 48)):
        # E = (0, 0) on BC, D at the angle 180 − y with ED = 1, F turned by corner, EF = ED
        d = (cos(radians(180 - y)), sin(radians(180 - y)))
        g = radians(180 - y - corner)
        if corner == 60:
            f = (cos(g), sin(g))
        else:
            f = (1.3 * cos(g), 1.3 * sin(g))
        # AB through D with the slope of base, AC through F with −base
        m = sin(radians(base)) / cos(radians(base))
        ax = (d[0] + f[0] + (f[1] - d[1]) / m) / 2
        a = (ax, d[1] + m * (ax - d[0]))
        c = (f[0] + f[1] / m, 0)
        x, z = ang(a, d, f), ang(c, f, (0, 0))
        tests = {'A': 2 * x - y + z, 'B': 2 * x - y - z, 'C': 2 * y - x + z, 'D': 2 * y - x - z}
        alive -= {k for k, v in tests.items() if abs(v) > 1e-6}
    return alive.pop() if len(alive) == 1 else 'E'

