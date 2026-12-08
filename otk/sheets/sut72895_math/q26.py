"""ข้อ 26 — เส้นตรงตั้งฉากกับ L₁, L₂ ผ่านจุดตัด (1, −1, 2): direction d₁ × d₂ = ⟨2, −1, 1⟩.

Option 3 (1, −1, 2) + t⟨2, −1, 1⟩ and option 4 (3, −2, 3) + t⟨2, −1, 1⟩ are the same line, so "more than one"
(option 5) holds. The answer is the tuple of true options: (3, 4, 5). ``check`` tests each option with numpy:
orthogonal to both directions, and through the intersection point (solved by least squares).
"""

import numpy as np

from ._vec import cross, parallel, sub

OPTIONS = {1: ((2.0, 1.0, 2.0), (1.0, 3.0, 1.0)), 2: ((1.0, -1.0, 2.0), (1.0, 3.0, 1.0)),
           3: ((1.0, -1.0, 2.0), (2.0, -1.0, 1.0)), 4: ((3.0, -2.0, 3.0), (2.0, -1.0, 1.0))}
PARAMS = {"a": (2.0, 2.0, 3.0), "d1": (1.0, 3.0, 1.0), "b": (2.0, 3.0, 4.0), "d2": (1.0, 4.0, 2.0)}
ANSWER = (3, 4, 5)
VARIANTS = [{"a": (0.0, -4.0, 1.0)}, {"b": (0.0, -9.0, -2.0)}, {"a": (3.0, 2.0, 3.0), "b": (3.0, 3.0, 4.0)}]


def _more(good):
    return tuple(good) + ((5,) if len(good) > 1 else ())


def _meet(a, d1, b, d2):
    det = d1[0] * -d2[1] + d2[0] * d1[1]
    rx, ry = b[0] - a[0], b[1] - a[1]
    t = (rx * -d2[1] + d2[0] * ry) / det
    return tuple(p + t * q for p, q in zip(a, d1))


def solve(a=(2.0, 2.0, 3.0), d1=(1.0, 3.0, 1.0), b=(2.0, 3.0, 4.0), d2=(1.0, 4.0, 2.0)):
    n = cross(d1, d2)
    p = _meet(a, d1, b, d2)
    return _more([k for k, (q, d) in OPTIONS.items() if parallel(d, n) and parallel(sub(q, p), d)])


def check(a=(2.0, 2.0, 3.0), d1=(1.0, 3.0, 1.0), b=(2.0, 3.0, 4.0), d2=(1.0, 4.0, 2.0)):
    (t, _s), *_ = np.linalg.lstsq(np.column_stack([d1, -np.array(d2)]), np.subtract(b, a), rcond=None)
    p = np.array(a) + t * np.array(d1)
    good = []
    for k, (q, d) in OPTIONS.items():
        if abs(np.dot(d, d1)) > 1e-9 or abs(np.dot(d, d2)) > 1e-9:
            continue
        (u,), res, *_ = np.linalg.lstsq(np.array(d, ndmin=2).T, p - np.array(q), rcond=None)
        if np.allclose(np.array(q) + u * np.array(d), p):
            good.append(k)
    return _more(good)
