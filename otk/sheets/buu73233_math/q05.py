"""ข้อ 5 — l₁: (1, 6, 1) + t(1, 1, 0), l₂: x + 3 = (y − 1)/2 = z, i.e. (−3, 1, 0) + s(1, 2, 1): normal d₁ × d₂ = (1, −1, 1), and the plane through
(1, 6, 1) is x − y + z = −4 (it contains (−3, 1, 0) too).

The answer is (a, b, c, d) for ax + by + cz = d, scaled so a = 1. ``check`` fits a plane through four points of the two lines
(numpy SVD).
"""

import numpy as np

PARAMS = {"q": (-3.0, 1.0, 0.0)}
P1, D1, D2 = (1.0, 6.0, 1.0), (1.0, 1.0, 0.0), (1.0, 2.0, 1.0)
ANSWER = (1.0, -1.0, 1.0, -4.0)
VARIANTS = [{"q": (0.0, 0.0, 0.0)}, {"q": (2.0, 1.0, 5.0)}, {"q": (-1.0, 3.0, 2.0)}]
TOL = 1e-9


def solve(q=(-3.0, 1.0, 0.0)):
    """With l₂ through q: when the lines are parallel-free and coplanar the normal is d₁ × d₂; otherwise the plane through
    l₁ and the point q has normal d₁ × (q − P₁)."""
    def cross(u, v):
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

    n = cross(D1, D2)
    w = tuple(b - a for a, b in zip(P1, q))
    if abs(sum(a * b for a, b in zip(n, w))) > 1e-12:
        return None                                    # the lines do not lie in one plane
    d = sum(a * b for a, b in zip(n, P1))
    return tuple(v / n[0] for v in n) + (d / n[0],)


def check(q=(-3.0, 1.0, 0.0)):
    pts = np.array([np.array(P1) + t * np.array(D1) for t in (0.0, 1.0)] + [np.array(q) + s * np.array(D2) for s in (0.0, 1.0)])
    centre = pts.mean(axis=0)
    _, sv, vt = np.linalg.svd(pts - centre)
    if sv[-1] > 1e-9:
        return None
    n = vt[-1]
    return tuple(float(v / n[0]) for v in n) + (float(n @ centre / n[0]),)
