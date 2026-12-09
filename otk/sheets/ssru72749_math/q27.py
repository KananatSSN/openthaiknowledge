"""ข้อ 24.1 — H = {[[1, a], [0, 1]] : a ∈ D} (D = R): I ∈ H and [[1, a], [0, 1]][[1, b], [0, 1]]⁻¹ = [[1, a − b], [0, 1]] ∈ H: a subgroup. (For
D = the nonnegative reals the inverses leave H; for D = Z it is again a subgroup.)

The answer is the verdict. ``check`` samples a, b ∈ D and tests A B⁻¹ ∈ H with numpy.
"""

import random

import numpy as np

PARAMS = {"D": "R"}
ANSWER = "subgroup"
VARIANTS = [{"D": "nonneg"}, {"D": "Z"}, {"D": "positive"}]


def _member(a, D):
    return {"R": True, "Z": abs(a - round(a)) < 1e-9, "nonneg": a >= -1e-12, "positive": a > 1e-12}[D]


def solve(D="R"):
    return "subgroup" if D in ("R", "Z") else "not a subgroup"


def check(D="R"):
    rng = random.Random(12)

    def sample():
        a = rng.uniform(0.1, 5)
        return float(round(a * 3) - 7) if D == "Z" else (a if D in ("nonneg", "positive") else a - 2.5)

    def M(a):
        return np.array([[1.0, a], [0.0, 1.0]])

    def inH(X):
        return abs(X[0, 0] - 1) < 1e-9 and abs(X[1, 1] - 1) < 1e-9 and abs(X[1, 0]) < 1e-9 and _member(X[0, 1], D)

    ok = inH(np.eye(2)) and all(inH(M(a) @ np.linalg.inv(M(b))) for a, b in ((sample(), sample()) for _ in range(100)))
    return "subgroup" if ok else "not a subgroup"
