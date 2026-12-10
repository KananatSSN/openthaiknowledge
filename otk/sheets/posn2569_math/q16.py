"""ข้อ 16 — walking the figure's six edges at headings 0°, 120°, 240°, 300°, 240°, 300° with lengths u, 30, 5, 5, v, 5, closure gives
v = 30 − 15 = 15 and u = 30 − 10 = 20: perimeter 80.

The answer is the perimeter for the long side L and short side s. ``check`` solves the closure equations numerically."""

PARAMS = {'L': 30, 's': 5}
ANSWER = 80
VARIANTS = [{'L': 40}, {'s': 6}, {'L': 50, 's': 8}]
TOL = 1e-9
NOTE = 'Edge headings are read from the figure (page 5); the notes in the bank record them.'


def solve(L=30, s=5):
    return 3 * L - 2 * s


def check(L=30, s=5):
    import math
    import numpy as np
    hd = [0, 120, 240, 300, 240, 300]
    d = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in hd]
    known = [None, L, s, s, None, s]
    rhs = -sum(np.array(d[i]) * known[i] for i in range(6) if known[i] is not None)
    M = np.array([[d[0][0], d[4][0]], [d[0][1], d[4][1]]])
    u, v = np.linalg.solve(M, rhs)
    assert s < u < L and s < v < L
    w = u + v + L + 3 * s
    return int(round(w)) if abs(w - round(w)) < 1e-6 else w
