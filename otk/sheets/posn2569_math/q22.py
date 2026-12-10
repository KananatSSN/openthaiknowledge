"""ข้อ 22 — with A = (0, 0), B = (2R, 0), D = (−R, 0), tangency puts C at (R/2, √3R/2) and E at (3R/2, √3R/2); [BCE] = √3R²/4 =
15√3/π gives πR² = 60.

The answer is the circle's area for [BCE] = K√3/π. ``check`` finds C as a tangent point numerically and scales."""

PARAMS = {'K': 15}
ANSWER = 60
VARIANTS = [{'K': 10}, {'K': 7}, {'K': 25}]
TOL = 1e-9
NOTE = "The printed area is 15√3/π (the π is lost in the text layer; the bank's notes checked the page)."


def solve(K=15):
    return 4 * K


def check(K=15):
    import math
    R = 1.0
    Oc, D = (R, 0.0), (-R, 0.0)
    # tangent from D: the angle at O between OD and OC is arccos(R / |OD|)
    phi = math.acos(R / math.dist(Oc, D))
    C = (Oc[0] - R * math.cos(phi), R * math.sin(phi))
    E = (2 * Oc[0] - C[0], C[1])
    B = (2 * R, 0.0)
    area1 = abs((C[0] - B[0]) * (E[1] - B[1]) - (C[1] - B[1]) * (E[0] - B[0])) / 2
    # area scales with R^2: area = area1 R^2 = K sqrt(3)/pi
    R2 = K * math.sqrt(3) / math.pi / area1
    v = math.pi * R2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
