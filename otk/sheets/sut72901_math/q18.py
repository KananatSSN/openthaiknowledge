"""ข้อ 18 — ข้อความที่ไม่ถูกต้องสำหรับ u, v ไม่ขนานและไม่เป็นศูนย์: (u × v)•(u × v) = |u × v|² > 0, so option 3 is false.

``solve`` uses the identities (u • (v × u) = 0, w × (−w) = 0, u × u = 0); ``check`` evaluates with numpy for the given
u, v. The answer is the tuple of false statements.
"""

import numpy as np

PARAMS = {"u": (1.0, 2.0, 3.0), "v": (-2.0, 0.5, 1.0)}
ANSWER = (3,)
VARIANTS = [{"u": (1.0, 0.0, 0.0), "v": (0.0, 1.0, 0.0)}, {"v": (4.0, -1.0, 2.0)}, {"u": (0.3, -0.7, 2.0)}]
ALWAYS_ZERO = {1: True, 2: True, 3: False, 4: True, 5: True}  # by the identities above


def solve(u=(1.0, 2.0, 3.0), v=(-2.0, 0.5, 1.0)):
    return tuple(k for k, zero in ALWAYS_ZERO.items() if not zero)


def check(u=(1.0, 2.0, 3.0), v=(-2.0, 0.5, 1.0)):
    u, v = np.array(u), np.array(v)
    values = {1: np.dot(u, np.cross(v, u)), 2: np.linalg.norm(np.cross(np.cross(u, v), np.cross(v, u))),
              3: np.dot(np.cross(u, v), np.cross(u, v)), 4: np.dot(v, np.cross(u, u)),
              5: np.linalg.norm(np.cross(np.cross(u, u), np.cross(v, v)))}
    return tuple(k for k, val in values.items() if abs(val) > 1e-9)
