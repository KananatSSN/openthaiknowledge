"""ข้อ 33 — g₁ + g₂ = 0 + h(y − x): the answer is the coefficients of (y, x): (h, −h) = (1, −1).

``check`` finds the z-extremes at sample points by barycentric membership and fits.
"""

from otk.sheets._shared.calculus import project

from ._tetra import inside

PARAMS = {"h": 1.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]
TOL = 1e-3


def solve(h=1.0):
    return (h, -h)


def check(h=1.0):
    pts = [(0.1, 0.6), (0.2, 0.9), (0.3, 0.5), (0.05, 0.3)]
    n = 4000
    sums = []
    for x, y in pts:
        zs = [h * k / n for k in range(n + 1) if inside(h, x, y, h * k / n)]
        sums.append(min(zs) + max(zs))
    return tuple(round(v, 3) for v in project(range(len(pts)), sums, [lambda i: pts[i][1], lambda i: pts[i][0]]))
