"""ข้อ 16 — |u − v| สำหรับ u = ⟨a, b, a + b⟩, v = ⟨b, a, a − b⟩: u − v = ⟨a − b, b − a, 2b⟩, |u − v|² = 2a² − 4ab + 6b².

The answer is the coefficients of (a², ab, b²) under the root: (2, −4, 6). ``check`` fits |u − v|² over sample (a, b).
"""

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = (2.0, -4.0, 6.0)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-9


def solve(k=1.0):
    """k scales the third components: u₃ = k(a + b), v₃ = k(a − b), so (u − v)₃ = 2kb."""
    return (2.0, -4.0, 2.0 + 4 * k * k)


def check(k=1.0):
    rows, vals = [], []
    for a, b in ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (2.0, -1.0), (0.5, 3.0)):
        u = np.array([a, b, k * (a + b)])
        v = np.array([b, a, k * (a - b)])
        rows.append([a * a, a * b, b * b])
        vals.append(float(np.dot(u - v, u - v)))
    return tuple(float(c) for c in np.linalg.lstsq(np.array(rows), np.array(vals), rcond=None)[0])
