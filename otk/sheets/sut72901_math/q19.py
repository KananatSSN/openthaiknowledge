"""ข้อ 19 — ถ้า u•(v × w) = T (T = 15) ข้อใดไม่ถูกต้อง: w•(u × v) = +T (cyclic), so option 2 ("−15") is false.

Each option is ±det of a row order: even permutations of (u, v, w) give +T. ``solve`` counts transpositions;
``check`` builds vectors with that triple product and evaluates with numpy. The answer is the tuple of false options.
"""

import numpy as np

# option: (order of u, v, w in a•(b × c), the printed value as a multiple of T)
OPTIONS = {1: ("wvu", -1), 2: ("wuv", -1), 3: ("uwv", -1), 4: ("vwu", 1), 5: ("vuw", -1)}
PARAMS = {"T": 15.0}
ANSWER = (2,)
VARIANTS = [{"T": -4.0}, {"T": 1.0}, {"T": 2.5}]


def _sign(order):
    perm = ["uvw".index(c) for c in order]
    swaps = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
    return -1 if swaps % 2 else 1


def solve(T=15.0):
    return tuple(k for k, (order, printed) in OPTIONS.items() if _sign(order) != printed)


def check(T=15.0):
    vec = {"u": np.array([T, 0.0, 0.0]), "v": np.array([0.3, 1.0, 0.0]), "w": np.array([-0.2, 0.7, 1.0])}
    assert abs(np.dot(vec["u"], np.cross(vec["v"], vec["w"])) - T) < 1e-9
    out = []
    for k, (order, printed) in OPTIONS.items():
        a, b, c = (vec[ch] for ch in order)
        if abs(np.dot(a, np.cross(b, c)) - printed * T) > 1e-9:
            out.append(k)
    return tuple(out)
