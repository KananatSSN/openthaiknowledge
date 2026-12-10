"""ข้อ 23 — with A = (0, 0), C = (3, 0), D = (5, 0): B = (7/3, 4√2/3) (AB = 3, BC = 2) and BC produced meets the perpendicular at D in
G = (5, −4√2); the circle through A, B, G meets AD again at F = (7, 0), so DE = DA·DF/DG = 10/(4√2) and EG/DE = 21/5.

The answer is EG/DE for AB = r, BC = CD = k. ``solve`` uses the power of D; ``check`` intersects the line x = D with the circle."""

PARAMS = {'r': 3.0, 'k': 2.0}
ANSWER = 4.2
VARIANTS = [{'k': 1.5}, {'r': 4.0}, {'r': 5.0, 'k': 3.0}]
TOL = 1e-9
NOTE = 'B, C and G are collinear and E, D, G lie on the perpendicular to AF at D, as the figure draws them.'


def solve(r=3.0, k=2.0):
    import math
    cos_t = 1 - k * k / (2 * r * r)
    B = (r * cos_t, r * math.sqrt(1 - cos_t * cos_t))
    C, xd = (r, 0.0), r + k
    t = (xd - C[0]) / (C[0] - B[0])
    G = (xd, C[1] + t * (C[1] - B[1]))
    # circle x^2 + y^2 + u x + w y = 0 through B and G
    a11, a12, b1 = B[0], B[1], -(B[0] ** 2 + B[1] ** 2)
    a21, a22, b2 = G[0], G[1], -(G[0] ** 2 + G[1] ** 2)
    det = a11 * a22 - a12 * a21
    u = (b1 * a22 - a12 * b2) / det
    xf = -u
    dg = abs(G[1])
    de = xd * (xf - xd) / dg
    v = (de + dg) / de
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(r=3.0, k=2.0):
    import math
    import numpy as np
    cos_t = 1 - k * k / (2 * r * r)
    B = np.array([r * cos_t, r * math.sqrt(1 - cos_t * cos_t)])
    C = np.array([r, 0.0])
    xd = r + k
    G = C + (C - B) * (xd - C[0]) / (C[0] - B[0])
    A = np.array([0.0, 0.0])
    M = np.array([[2 * (B - A)[0], 2 * (B - A)[1]], [2 * (G - A)[0], 2 * (G - A)[1]]])
    Oc = np.linalg.solve(M, np.array([B @ B, G @ G]))
    R2 = Oc @ Oc
    ys = [Oc[1] + s * math.sqrt(R2 - (xd - Oc[0]) ** 2) for s in (1, -1)]
    yE = max(ys, key=lambda y: abs(y - G[1]))
    v = abs(yE - G[1]) / abs(yE)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
