"""ข้อ 2.12 — three 60° blades between radii 2 and 6 give 3·(1/6)·π(36 − 4) = 16π, plus the central disc π: 17π.

The answer is the area divided by π. ``d`` are the diameters; ``blades`` and ``deg`` describe the blades. ``check`` counts grid points
with numpy."""

PARAMS = {'d': (12, 4, 2), 'blades': 3, 'deg': 60}
ANSWER = 17.0
VARIANTS = [{'d': (10, 4, 2)}, {'deg': 45}, {'d': (12, 6, 2), 'blades': 4}]
TOL = 0.05
NOTE = "The blade angle (60°) is read from the figure; the stem's last words are clipped."


def solve(d=(12, 4, 2), blades=3, deg=60):
    R, r, c = (x / 2 for x in d)
    return blades * deg / 360 * (R * R - r * r) + c * c


def check(d=(12, 4, 2), blades=3, deg=60):
    import numpy as np
    R, r, c = (x / 2 for x in d)
    n = 3001
    g = np.linspace(-R, R, n)
    X, Y = np.meshgrid(g, g)
    rho = np.hypot(X, Y)
    th = np.degrees(np.arctan2(Y, X)) % 360
    blade = np.zeros_like(rho, dtype=bool)
    for k in range(blades):
        a = k * 360 / blades
        blade |= ((th - a) % 360) < deg
    inside = ((rho >= r) & (rho <= R) & blade) | (rho <= c)
    area = inside.mean() * (2 * R) ** 2
    return float(area / np.pi)
