"""ข้อ 14 — แนววิถีตั้งฉากกับเส้นตรงที่ผ่านจุด (p, q) (ที่นี่จุดกำเนิด, p = q = 0): the lines have y′ = (y − q)/(x − p), the
trajectories y′ = −(x − p)/(y − q), so (x − p)² + (y − q)² = C: x² + y² = C, circles about the point.

The answer is the common center (p, q) = (0, 0). ``check`` integrates the perpendicular field from two starting points
with RK4 and fits x² + y² + Dx + Ey + F = 0 to each by least squares; the center is (−D/2, −E/2).
"""

import numpy as np

from otk.sheets._shared.calculus import rk4

PARAMS = {"p": 0.0, "q": 0.0}
ANSWER = (0.0, 0.0)
VARIANTS = [{"p": 1.0}, {"q": -2.0}, {"p": 0.5, "q": 1.5}]
TOL = 1e-6


def solve(p=0.0, q=0.0):
    return (p, q)


def check(p=0.0, q=0.0):
    centers = []
    for start in (1.0, 2.0):
        x0, y0 = p + start, q + 1.0
        pts = [(x0, y0)]
        for x1 in np.linspace(x0, x0 - 0.6 * start, 8)[1:]:
            y = rk4(lambda x, s: [-(x - p) / (s[0] - q)], pts[-1][0], [pts[-1][1]], float(x1), steps=200)[0]
            pts.append((float(x1), float(y)))
        m = np.array([[x, y, 1.0] for x, y in pts])
        (d, e, _), *_ = np.linalg.lstsq(m, np.array([-(x * x + y * y) for x, y in pts]), rcond=None)
        centers.append((-d / 2, -e / 2))
    return tuple(float(v) for v in np.mean(centers, axis=0))
