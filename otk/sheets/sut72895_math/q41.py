"""ข้อ 41 — L ผ่าน (8/3, 0, 1) ทิศ 2i − 2j + k ตัดระนาบ P ผ่าน (4, −4, 1/3) ตั้งฉาก 3i + 2j + 6k.

P: 3x + 2y + 6z = 6; along L, 3x + 2y + 6z = 14 + 8t, so t = −1 and the point is (2/3, 2, 0).
``check`` solves the 4×4 linear system (x, y, z, t) with numpy.
"""

import numpy as np

PARAMS = {"p": (8 / 3, 0.0, 1.0), "d": (2.0, -2.0, 1.0), "q": (4.0, -4.0, 1 / 3), "n": (3.0, 2.0, 6.0)}
ANSWER = (2 / 3, 2.0, 0.0)
VARIANTS = [{"p": (0.0, 0.0, 0.0)}, {"q": (1.0, 1.0, 1.0)}, {"d": (1.0, 0.0, 0.0), "n": (1.0, 1.0, 1.0)}]
TOL = 1e-9


def solve(p=(8 / 3, 0.0, 1.0), d=(2.0, -2.0, 1.0), q=(4.0, -4.0, 1 / 3), n=(3.0, 2.0, 6.0)):
    nq = sum(a * b for a, b in zip(n, q))
    t = (nq - sum(a * b for a, b in zip(n, p))) / sum(a * b for a, b in zip(n, d))
    return tuple(a + t * b for a, b in zip(p, d))


def check(p=(8 / 3, 0.0, 1.0), d=(2.0, -2.0, 1.0), q=(4.0, -4.0, 1 / 3), n=(3.0, 2.0, 6.0)):
    m = np.zeros((4, 4))
    rhs = np.zeros(4)
    for i in range(3):  # x_i − t d_i = p_i
        m[i, i], m[i, 3], rhs[i] = 1.0, -d[i], p[i]
    m[3, :3], rhs[3] = n, float(np.dot(n, q))
    return tuple(float(v) for v in np.linalg.solve(m, rhs)[:3])
