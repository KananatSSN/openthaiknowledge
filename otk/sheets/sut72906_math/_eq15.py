"""⟨x, −z, x⟩ + ⟨z, x, z⟩ = y⟨2, 1, −1⟩ + ⟨a, b, c⟩ (a, b, c = 5, 0, 8): x + z = 2y + a, x − z = y + b, x + z = −y + c."""

import numpy as np


def by_hand(a=5.0, b=0.0, c=8.0):
    y = (c - a) / 3
    s = c - y          # x + z
    d = y + b          # x − z
    return (s + d) / 2, y, (s - d) / 2


def by_numpy(a=5.0, b=0.0, c=8.0):
    m = np.array([[1.0, -2.0, 1.0], [1.0, -1.0, -1.0], [1.0, 1.0, 1.0]])
    return tuple(float(v) for v in np.linalg.solve(m, np.array([a, b, c])))
