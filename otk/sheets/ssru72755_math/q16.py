"""ข้อ 4.1 — S = {xK : x ∈ R} with K = [[1, 1], [1, 1]]: K² = 2K, so S is a subring; but KE₁₁ = [[1, 0], [1, 0]] ∉ S and E₁₁K ∉ S: neither a right
nor a left ideal, so not an ideal.

The answer is (subring?, right ideal?, left ideal?, ideal?). ``solve`` tests K² ∈ span K and KE_ij, E_ijK ∈ span K exactly; ``check``
multiplies random matrices with numpy.
"""

import random

import numpy as np

PARAMS = {"K": ((1, 1), (1, 1))}
ANSWER = (True, False, False, False)
VARIANTS = [{"K": ((1, 0), (0, 1))}, {"K": ((1, 0), (0, 0))}, {"K": ((0, 1), (0, 0))}]


def _in_span(M, K):
    K = np.array(K, dtype=float)
    M = np.array(M, dtype=float)
    c = (M * K).sum() / (K * K).sum()
    return bool(np.allclose(M, c * K))


def solve(K=((1, 1), (1, 1))):
    Km = np.array(K, dtype=float)
    E = [np.eye(2)[:, [i]] @ np.eye(2)[[j], :] for i in range(2) for j in range(2)]
    sub = _in_span(Km @ Km, K)
    right = all(_in_span(Km @ e, K) for e in E)
    left = all(_in_span(e @ Km, K) for e in E)
    return (sub, right, left, right and left)


def check(K=((1, 1), (1, 1))):
    rng = random.Random(19)
    Km = np.array(K, dtype=float)

    def ok(f):
        return all(_in_span(f(rng.uniform(-3, 3) * Km, np.array([[rng.uniform(-3, 3) for _ in range(2)] for _ in range(2)])), K)
                   for _ in range(40))

    sub = all(_in_span((rng.uniform(-3, 3) * Km) @ (rng.uniform(-3, 3) * Km), K) for _ in range(40))
    right = ok(lambda s, m: s @ m)
    left = ok(lambda s, m: m @ s)
    return (sub, right, left, right and left)
