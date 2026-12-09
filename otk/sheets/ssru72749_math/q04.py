"""ข้อ 4 — orders: [[1, 1], [−1, 0]] has order 6 (x² − x + 1 divides x⁶ − 1); 4 in Z₁₆ has order 4; 3 in Z₁₃* has order 3 (27 ≡ 1);
cis(2π/K) (K = 12, the printed √3/2 + i/2) has order K; (0, 2) in Z₂ × Z₁₀ has order 5. The largest is option (4).

``solve`` uses the formulas; ``check`` iterates powers. The answer is the tuple of options with the largest order.
"""

import cmath
import math

import numpy as np

PARAMS = {"K": 12}
ANSWER = (4,)
VARIANTS = [{"K": 4}, {"K": 6}, {"K": 3}]


def _top(orders):
    m = max(orders.values())
    return tuple(k for k, v in orders.items() if v == m)


def solve(K=12):
    return _top({1: 6, 2: 16 // math.gcd(4, 16), 3: 3, 4: K, 5: 10 // math.gcd(2, 10)})


def check(K=12):
    A = np.array([[1.0, 1.0], [-1.0, 0.0]])
    k1, P = 1, A.copy()
    while not np.allclose(P, np.eye(2)):
        P, k1 = P @ A, k1 + 1
    k2, s = 1, 4
    while s:
        s, k2 = (s + 4) % 16, k2 + 1
    k3, r = 1, 3
    while r != 1:
        r, k3 = r * 3 % 13, k3 + 1
    z = cmath.exp(2j * math.pi / K)
    k4, w = 1, z
    while abs(w - 1) > 1e-9:
        w, k4 = w * z, k4 + 1
    k5, t = 1, (0, 2)
    while t != (0, 0):
        t, k5 = ((t[0] + 0) % 2, (t[1] + 2) % 10), k5 + 1
    return _top({1: k1, 2: k2, 3: k3, 4: k4, 5: k5})
