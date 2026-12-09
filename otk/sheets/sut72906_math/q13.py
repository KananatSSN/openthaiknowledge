"""ข้อ 13 — ข้อสรุปที่ไม่ถูกต้อง (u, v ไม่เป็นศูนย์และไม่ขนานกัน): u × (v × u) = −u × (u × v), so option 2 is false; the
others are symmetric or both sides are zero. ``solve`` uses the identities a × b = −b × a and a × a = 0;
``check`` evaluates both sides with numpy. The answer is the tuple of false options.
"""

import numpy as np

PARAMS = {"u": (1.0, 2.0, 3.0), "v": (-2.0, 0.5, 1.0)}
ANSWER = (2,)
VARIANTS = [{"u": (1.0, 0.0, 0.0), "v": (0.0, 3.0, 0.0)}, {"v": (4.0, -1.0, 2.0)}, {"u": (0.3, -0.7, 2.0)}]
# by the identities: 1 symmetric dot product; 2 sides differ by a sign (non-zero when u, v are not parallel);
# 3 both w × (−w) = 0; 4 both scalar triple products with a repeated vector = 0; 5 both 0 × 0
HOLDS = {1: True, 2: False, 3: True, 4: True, 5: True}


def solve(u=(1.0, 2.0, 3.0), v=(-2.0, 0.5, 1.0)):
    return tuple(k for k, ok in HOLDS.items() if not ok)


def check(u=(1.0, 2.0, 3.0), v=(-2.0, 0.5, 1.0)):
    u, v = np.array(u), np.array(v)
    c, x = np.cross, np.dot
    sides = {1: (x(c(v, u), c(u, v)), x(c(u, v), c(v, u))), 2: (c(u, c(v, u)), c(u, c(u, v))),
             3: (c(c(u, v), c(v, u)), c(c(v, u), c(u, v))), 4: (x(u, c(v, u)), x(v, c(u, v))),
             5: (c(c(u, u), c(v, v)), c(c(v, v), c(u, u)))}
    return tuple(k for k, (a, b) in sides.items() if not np.allclose(a, b))
