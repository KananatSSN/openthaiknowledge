"""ข้อ 6.1 — H = {diag(1, a, b) : ab = 1} ≤ GL₃(R): I ∈ H and diag(1, a, 1/a)·diag(1, c, 1/c)⁻¹ = diag(1, a/c, c/a) ∈ H.

A "show that" item; the answer records the verdict. ``check`` samples a, c, forms A C⁻¹ with numpy and tests membership.
"""

import random

import numpy as np

PARAMS = {"k": 1.0}
ANSWER = "subgroup"
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(k=1.0):
    """H = {diag(1, a, b) : ab = k}: a subgroup only for k = 1 (I needs k = 1)."""
    return "subgroup" if k == 1 else "not a subgroup"


def check(k=1.0):
    rng = random.Random(13)

    def M(a):
        return np.diag([1.0, a, k / a])

    def inH(X):
        return np.allclose(X, np.diag(np.diag(X))) and abs(X[0, 0] - 1) < 1e-9 and abs(X[1, 1] * X[2, 2] - k) < 1e-9

    ok = inH(np.eye(3)) and all(inH(M(a) @ np.linalg.inv(M(c))) for a, c in
                                ((rng.choice([-1, 1]) * rng.uniform(0.2, 4), rng.choice([-1, 1]) * rng.uniform(0.2, 4)) for _ in range(100)))
    return "subgroup" if ok else "not a subgroup"
