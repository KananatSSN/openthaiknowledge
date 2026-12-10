"""ข้อ 15.1 — H = {diag(1, b^x) : x ∈ R} (b = 2) in GL₂(R): I ∈ H (x = 0) and diag(1, b^x)·diag(1, b^y)⁻¹ = diag(1, b^{x−y}) ∈ H: a subgroup.

The answer is the verdict. ``check`` samples x, y, forms A B⁻¹ with numpy and tests membership (top-left 1, off-diagonals 0, a
positive bottom-right entry whose log base b is real).
"""

import math
import random

import numpy as np

PARAMS = {"b": 2.0}
ANSWER = "subgroup"
VARIANTS = [{"b": 3.0}, {"b": 0.5}, {"b": 10.0}]


def solve(b=2.0):
    return "subgroup"


def check(b=2.0):
    def H(x):
        return np.diag([1.0, b ** x])

    def member(M):
        return abs(M[0, 0] - 1) < 1e-9 and abs(M[0, 1]) < 1e-9 and abs(M[1, 0]) < 1e-9 and M[1, 1] > 0 and math.isfinite(math.log(M[1, 1]))

    rng = random.Random(6)
    ok = member(np.eye(2)) and all(member(H(x) @ np.linalg.inv(H(y))) for x, y in ((rng.uniform(-4, 4), rng.uniform(-4, 4)) for _ in range(100)))
    return "subgroup" if ok else "not a subgroup"
