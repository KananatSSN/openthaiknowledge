"""ข้อ 8.1 (digest 24) — the plane through x = y = z and (x − 1)/2 = y/3 = (z + 1)/4: normal ⟨1, 1, 1⟩ × ⟨2, 3, 4⟩ = ⟨1, −2, 1⟩, through
the origin: x − 2y + z = 0 (it contains (1, 0, −1)).

The answer is (a, b, c, d) for ax + by + cz = d with a = 1. ``check`` fits a plane through four points of the two lines (numpy SVD).
"""

import numpy as np

PARAMS = {"q": (1.0, 0.0, -1.0)}
D1, D2 = (1.0, 1.0, 1.0), (2.0, 3.0, 4.0)
ANSWER = (1.0, -2.0, 1.0, 0.0)
VARIANTS = [{"q": (3.0, 3.0, 3.0)}, {"q": (-1.0, -3.0, -5.0)}, {"q": (2.0, 1.0, 0.0)}]
TOL = 1e-9


def solve(q=(1.0, 0.0, -1.0)):
    n = (D1[1] * D2[2] - D1[2] * D2[1], D1[2] * D2[0] - D1[0] * D2[2], D1[0] * D2[1] - D1[1] * D2[0])
    if abs(sum(a * b for a, b in zip(n, q))) > 1e-12:
        return None                                    # the second line misses the first line's plane: no common plane
    return tuple(v / n[0] for v in n) + (0.0,)


def check(q=(1.0, 0.0, -1.0)):
    pts = np.array([np.array(D1) * t for t in (0.0, 1.0)] + [np.array(q) + s * np.array(D2) for s in (0.0, 1.0)])
    centre = pts.mean(axis=0)
    _, sv, vt = np.linalg.svd(pts - centre)
    if sv[-1] > 1e-9:
        return None
    n = vt[-1]
    return tuple(float(v / n[0]) for v in n) + (float(n @ centre / n[0]) + 0.0,)
