"""ข้อ 4 — orders: [[−1, 1], [0, 1]] has order 2; cis(2π/K) (K = 8, the printed √2/2 + (√2/2)i) has order K; 5 in Z₁₂* has order 2;
6 in Z₁₂ has order 2; (2 4) has order 2. The odd one out is option (2).

``solve`` uses the formulas (A² = I, cis(2π/K), 5² = 25 ≡ 1, 12/gcd(6, 12), a transposition); ``check`` iterates powers (numpy for the
matrix, complex multiplication, residues, permutation composition). The answer is the tuple of options whose order differs from
the rest.
"""

import cmath
import math
from collections import Counter

import numpy as np

from otk.sheets.ssru72745_math._grp import compose, cycle

PARAMS = {"K": 8}
ANSWER = (2,)
VARIANTS = [{"K": 3}, {"K": 6}, {"K": 12}]


def _odd(orders):
    common = Counter(orders.values()).most_common(1)[0][0]
    return tuple(k for k, v in orders.items() if v != common)


def solve(K=8):
    return _odd({1: 2, 2: K, 3: 2, 4: 12 // math.gcd(6, 12), 5: 2})


def check(K=8):
    A = np.array([[-1.0, 1.0], [0.0, 1.0]])
    k1, P = 1, A.copy()
    while not np.allclose(P, np.eye(2)):
        P, k1 = P @ A, k1 + 1
    z = cmath.exp(2j * math.pi / K)
    k2, w = 1, z
    while abs(w - 1) > 1e-9:
        w, k2 = w * z, k2 + 1
    k3, r = 1, 5
    while r != 1:
        r, k3 = r * 5 % 12, k3 + 1
    k4, s = 1, 6
    while s:
        s, k4 = (s + 6) % 12, k4 + 1
    t = cycle(4, 2, 4)
    k5, p = 1, t
    while p != (0, 1, 2, 3):
        p, k5 = compose(p, t), k5 + 1
    return _odd({1: k1, 2: k2, 3: k3, 4: k4, 5: k5})
