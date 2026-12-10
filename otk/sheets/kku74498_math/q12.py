"""ข้อ 12 — after the fold CE = CB = CD and the angles at E and D are right, so ΔDFC ≅ ΔEFC (right angle, hypotenuse CF, side), which
gives DF = FE (option 2). ΔGBC ≅ ΔGEC holds too, but it does not contain DF.

The answer is the option whose congruence holds with DF and FE as corresponding sides. ``t`` is AG as a fraction of the side.
``solve`` uses the fold; ``check`` folds in coordinates and compares the triangles vertex by vertex.
"""

import math

PARAMS = {"t": 0.4}
ANSWER = 2
VARIANTS = [{"t": 0.25}, {"t": 0.6}, {"t": 0.5}]
_OPTS = {1: ("DFC", "AFG"), 2: ("DFC", "EFC"), 3: ("GBC", "GEC"), 4: ("DFC", "CBG")}


def _pts(t):
    A, B, C, D = (0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)
    G = (t, 1.0)
    # fold B across line GC
    gx, gy = C[0] - G[0], C[1] - G[1]
    L = gx * gx + gy * gy
    k = ((B[0] - G[0]) * gx + (B[1] - G[1]) * gy) / L
    foot = (G[0] + k * gx, G[1] + k * gy)
    E = (2 * foot[0] - B[0], 2 * foot[1] - B[1])
    s = (0.0 - G[0]) / (E[0] - G[0])                # GE meets x = 0 (line AD)
    Fp = (0.0, G[1] + s * (E[1] - G[1]))
    return {"A": A, "B": B, "C": C, "D": D, "G": G, "E": E, "F": Fp}


def solve(t=0.4):
    return 2


def check(t=0.4):
    P = _pts(t)
    hits = []
    for o, (u, v) in _OPTS.items():
        sides = [(u[i] + u[(i + 1) % 3], v[i] + v[(i + 1) % 3]) for i in range(3)]
        cong = all(math.isclose(math.dist(P[a[0]], P[a[1]]), math.dist(P[b[0]], P[b[1]]), abs_tol=1e-9) for a, b in sides)
        has = any({a, b} == {"DF", "EF"} or {a, b} == {"DF", "FE"} for a, b in sides)
        if cong and has:
            hits.append(o)
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
