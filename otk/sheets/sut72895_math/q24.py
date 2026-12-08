"""ข้อ 24 — จุดตัดของ L₁: (2, 2, 3) + t⟨1, 3, 1⟩ และ L₂: (2, 3, 4) + s⟨1, 4, 2⟩: t = s = −1 at (1, −1, 2).

``solve`` eliminates by hand (x gives t = s, then y); ``check`` solves the 3×2 system by least squares.
"""

import numpy as np

PARAMS = {"a": (2.0, 2.0, 3.0), "d1": (1.0, 3.0, 1.0), "b": (2.0, 3.0, 4.0), "d2": (1.0, 4.0, 2.0)}
ANSWER = (1.0, -1.0, 2.0)
VARIANTS = [{"a": (3.0, 5.0, 4.0)}, {"b": (1.0, -1.0, 2.0)}, {"a": (4.0, 8.0, 5.0), "b": (3.0, 3.0, 2.0)}]
TOL = 1e-9


def solve(a=(2.0, 2.0, 3.0), d1=(1.0, 3.0, 1.0), b=(2.0, 3.0, 4.0), d2=(1.0, 4.0, 2.0)):
    # a + t d1 = b + s d2 in x and y (2×2, Cramer's rule)
    det = d1[0] * -d2[1] - (-d2[0]) * d1[1]
    rx, ry = b[0] - a[0], b[1] - a[1]
    t = (rx * -d2[1] - (-d2[0]) * ry) / det
    return tuple(p + t * q for p, q in zip(a, d1))


def check(a=(2.0, 2.0, 3.0), d1=(1.0, 3.0, 1.0), b=(2.0, 3.0, 4.0), d2=(1.0, 4.0, 2.0)):
    m = np.column_stack([d1, -np.array(d2)])
    (t, s), *_ = np.linalg.lstsq(m, np.subtract(b, a), rcond=None)
    p = np.array(a) + t * np.array(d1)
    assert np.allclose(p, np.array(b) + s * np.array(d2))
    return tuple(float(v) for v in p)
