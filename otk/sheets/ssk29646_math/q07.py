"""ข้อ 1.7 — with u = x² + x + 1: u² = u + 6, u = 3 (u = −2 has no real x), so x² + x − 2 = 0 with roots 1, −2: sum −1.

The answer is the sum of the real solutions. ``check`` uses numpy's roots of the quartic."""

PARAMS = {'c': 7}
ANSWER = -1
VARIANTS = [{'c': 13}, {'c': 21}, {'c': 31}]


def solve(c=7):
    import math
    # u² − u − (c − 1) = 0
    s = 0
    for u in ((1 + math.sqrt(1 + 4 * (c - 1))) / 2, (1 - math.sqrt(1 + 4 * (c - 1))) / 2):
        d = 1 - 4 * (1 - u)
        if d > 0:
            s += -1
        elif d == 0:
            s += -0.5
    return s


def check(c=7):
    import numpy as np
    # (x² + x + 1)² − (x² + x + c)
    poly = np.polysub(np.polymul([1, 1, 1], [1, 1, 1]), [1, 1, c])
    rs = [r.real for r in np.roots(poly) if abs(r.imag) < 1e-7]
    v = sum(rs)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
