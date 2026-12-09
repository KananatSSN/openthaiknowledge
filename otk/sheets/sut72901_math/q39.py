"""ข้อ 39 — จุดตัดของ L: (3, 3, 3) + t⟨1, 1, 2⟩ กับแกน z: x = y = 0 at t = −3, (0, 0, −3).

``solve`` sets x = 0 and checks y = 0; ``check`` minimizes the distance to the z-axis by least squares.
"""

import numpy as np

PARAMS = {"point": (3.0, 3.0, 3.0), "direction": (1.0, 1.0, 2.0)}
ANSWER = (0.0, 0.0, -3.0)
VARIANTS = [{"point": (2.0, 2.0, 0.0)}, {"direction": (3.0, 3.0, 1.0)}, {"point": (-1.0, -1.0, 5.0), "direction": (1.0, 1.0, 0.0)}]
TOL = 1e-9


def solve(point=(3.0, 3.0, 3.0), direction=(1.0, 1.0, 2.0)):
    t = -point[0] / direction[0]
    assert abs(point[1] + t * direction[1]) < 1e-12
    return tuple(p + t * d for p, d in zip(point, direction))


def check(point=(3.0, 3.0, 3.0), direction=(1.0, 1.0, 2.0)):
    # p + t d = (0, 0, z): unknowns t, z
    m = np.array([[direction[0], 0.0], [direction[1], 0.0], [direction[2], -1.0]])
    (t, z), *_ = np.linalg.lstsq(m, -np.array(point), rcond=None)
    return tuple(float(p + t * d) for p, d in zip(point, direction))
