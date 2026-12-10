"""Subsets S of M₃(R) cut out by a zero pattern (``mask``: the entries allowed to be nonzero). ``solve`` decides from the pattern
(boolean matrix products), ``check`` with random matrices and numpy. The printed S is the diagonal matrices.
"""

import random

import numpy as np

DIAG = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
FULL = ((1, 1, 1),) * 3
VARIANTS = [{"mask": ((1, 1, 1), (0, 1, 1), (0, 0, 1))}, {"mask": ((1, 1, 1), (0, 0, 0), (0, 0, 0))},
            {"mask": ((1, 0, 0), (1, 0, 0), (1, 0, 0))}]


def _bool_product(P, Q):
    return tuple(tuple(int(any(P[i][k] and Q[k][j] for k in range(3))) for j in range(3)) for i in range(3))


def _inside(P, mask):
    return all(mask[i][j] or not P[i][j] for i in range(3) for j in range(3))


def by_pattern(mask, kind):
    """kind: "subring" (S·S ⊆ S), "right" (S·M ⊆ S) or "left" (M·S ⊆ S); S is closed under subtraction for any pattern."""
    other = {"subring": mask, "right": FULL, "left": FULL}[kind]
    P = _bool_product(other, mask) if kind == "left" else _bool_product(mask, other)
    return _inside(P, mask)


def by_sampling(mask, kind):
    rng = random.Random(5)
    M = np.array(mask, dtype=float)

    def sample(m):
        return np.array([[rng.uniform(-3, 3) for _ in range(3)] for _ in range(3)]) * m

    for _ in range(40):
        A = sample(M)
        B = sample(M) if kind == "subring" else sample(np.ones((3, 3)))
        P = B @ A if kind == "left" else A @ B
        if np.any(np.abs(P * (1 - M)) > 1e-12):
            return False
    return True
