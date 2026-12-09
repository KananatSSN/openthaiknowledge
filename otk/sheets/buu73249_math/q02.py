"""ข้อ 2 — (x² + k y²)dx − 2xy dy = 0 (k = 3): homogeneous; v = y/x gives x v′ = (1 + (k − 2)v²)/(2v), so
1 + (k − 2)v² = C x^{k−2}, i.e. x² + (k − 2)y² = C x^k: for k = 3, x² + y² = C x³.

The answer is (c, p) in x² + c y² = C xᵖ: (1, 3). ``check`` integrates with RK4 and, for each integer p in 1…6 but 2, fits
x² = C xᵖ − c y² by least squares; it keeps the p with zero residual.
"""

import numpy as np

from otk.sheets._shared.calculus import sample, trajectory

PARAMS = {"k": 3.0}
ANSWER = (1.0, 3.0)
VARIANTS = [{"k": 4.0}, {"k": 5.0}, {"k": 6.0}]
TOL = 1e-6


def solve(k=3.0):
    return (k - 2, k)


def check(k=3.0):
    xs = sample(1.0, 2.0, 12)
    ys = trajectory(lambda x, s: [(x * x + k * s[0] ** 2) / (2 * x * s[0])], 1.0, [0.7], xs)
    best = None
    for p in (1, 3, 4, 5, 6):  # p = 2 fits x² = C x² trivially
        m = np.column_stack([[x ** p for x in xs], [-y * y for y in ys]])
        coef, *_ = np.linalg.lstsq(m, np.array([x * x for x in xs]), rcond=None)
        res = float(np.linalg.norm(m @ coef - np.array([x * x for x in xs])))
        if best is None or res < best[0]:
            best = (res, float(coef[1]), float(p))
    return best[1:]
