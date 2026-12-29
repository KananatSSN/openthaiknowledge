"""ข้อ 13 — 3x² + 4(y − 2)² = 12 has foci (±1, 2), so y = 3x² − 1.

``check`` finds the foci from the ends of the axes and fits the parabola."""
from math import sqrt

PARAMS = {'v': -1}
ANSWER = '1'
VARIANTS = [{'v': -0.5}]
_P = ((sqrt(2 / 3), 1), (sqrt(3 / 2), 1), (1 / 2, 0), (1 / 3, 0))


def solve(v=-1):
    return ', '.join(str(i) for i, (x, y) in enumerate(_P, 1) if abs((2 - v) * x * x + v - y) < 1e-9) or 'ไม่มี'


def check(v=-1):
    def end(dx, dy):
        lo, hi = 0.0, 50.0
        for _ in range(200):
            t = (lo + hi) / 2
            x, y = t * dx, 2 + t * dy
            lo, hi = (t, hi) if 3 * x * x + 4 * y * y - 16 * y + 4 < 0 else (lo, t)
        return lo
    c2 = end(1, 0) ** 2 - end(0, 1) ** 2
    # y − v = kx² through (c, 2): the ratio (y − v)/x² is the same at every point
    return ', '.join(str(i) for i, (x, y) in enumerate(_P, 1) if abs((y - v) * c2 - (2 - v) * x * x) < 1e-9) or 'ไม่มี'
