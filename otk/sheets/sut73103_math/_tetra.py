"""The tetrahedron of ข้อ 6–8, with vertices (0,0,0), (1,0,0), (1,1,0), (1,1,h) — membership by barycentric coordinates."""

import numpy as np


def inside(h, x, y, z):
    v0 = np.array([0.0, 0.0, 0.0])
    edges = np.column_stack([np.array([1.0, 0, 0]) - v0, np.array([1.0, 1, 0]) - v0, np.array([1.0, 1, h]) - v0])
    lam = np.linalg.solve(edges, np.array([x, y, z]) - v0)
    return bool(np.all(lam >= -1e-12) and lam.sum() <= 1 + 1e-12)
