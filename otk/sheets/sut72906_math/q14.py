"""ข้อ 14 — ถ้า w•(v × u) = T (T = 15) ข้อใดถูกต้อง: u•(v × w) = −T (swapping u and w), option 2; the rest are off by a sign.

``solve`` counts transpositions from the order (w, v, u); ``check`` builds vectors with that triple product and evaluates
with numpy. The answer is the tuple of true options.
"""

import numpy as np

OPTIONS = {1: ("wuv", 1), 2: ("uvw", -1), 3: ("uwv", -1), 4: ("vwu", 1), 5: ("vuw", -1)}
PARAMS = {"T": 15.0}
ANSWER = (2,)
VARIANTS = [{"T": -4.0}, {"T": 1.0}, {"T": 2.5}]


def _sign(order):
    perm = ["wvu".index(ch) for ch in order]
    swaps = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
    return -1 if swaps % 2 else 1


def solve(T=15.0):
    return tuple(k for k, (order, printed) in OPTIONS.items() if _sign(order) == printed)


def check(T=15.0):
    vec = {"w": np.array([T, 0.0, 0.0]), "v": np.array([0.3, 1.0, 0.0]), "u": np.array([-0.2, 0.7, 1.0])}
    assert abs(np.dot(vec["w"], np.cross(vec["v"], vec["u"])) - T) < 1e-9
    out = []
    for k, (order, printed) in OPTIONS.items():
        a, b, c = (vec[ch] for ch in order)
        if abs(np.dot(a, np.cross(b, c)) - printed * T) < 1e-9:
            out.append(k)
    return tuple(out)
