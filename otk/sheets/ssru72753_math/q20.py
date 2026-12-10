"""ข้อ 7.1 — H = {[[a, 0], [b, c]] : ac = 1} ≤ GL₂(R): I ∈ H, and a product of lower-triangular matrices with diagonal product 1 is again one,
as is an inverse.

A "show that" item; the answer records the verdict. ``check`` samples matrices of H and tests A B⁻¹ ∈ H with numpy.
"""

import random

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = "subgroup"
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(k=1.0):
    """H = {[[a, 0], [b, c]] : ac = k}: a subgroup only for k = 1."""
    return "subgroup" if k == 1 else "not a subgroup"


def check(k=1.0):
    rng = random.Random(17)

    def M(a, b):
        return np.array([[a, 0.0], [b, k / a]])

    def inH(X):
        return abs(X[0, 1]) < 1e-9 and abs(X[0, 0] * X[1, 1] - k) < 1e-9

    pts = [(rng.choice([-1, 1]) * rng.uniform(0.2, 4), rng.uniform(-3, 3)) for _ in range(60)]
    ok = inH(np.eye(2)) and all(inH(M(*p) @ np.linalg.inv(M(*q))) for p, q in zip(pts, pts[1:]))
    return "subgroup" if ok else "not a subgroup"
