"""The tetrahedron of ข้อ 32–34: vertices (0,0,0), (0,1,0), (1,1,0), (0,1,h); barycentric membership."""

import numpy as np


def inside(h, x, y, z):
    edges = np.column_stack([[0.0, 1, 0], [1.0, 1, 0], [0.0, 1, h]])
    lam = np.linalg.solve(edges, np.array([x, y, z]))
    return bool(np.all(lam >= -1e-12) and lam.sum() <= 1 + 1e-12)
