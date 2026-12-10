"""ข้อ 18 — area = r·s gives s = 20; each small triangle's two sides along the original sides add to that side's tangent-free part, and
together the three perimeters equal the perimeter of ABC: 2s = 40.

The answer is x + y + z. A triangle with area 60 and inradius 3 is 8-15-17; ``solve`` returns 2·area/r from Heron's formula;
``check`` builds the parallels through the incentre and measures the three small triangles."""

PARAMS = {'sides': (8, 15, 17)}
ANSWER = 40
VARIANTS = [{'sides': (13, 14, 15)}, {'sides': (5, 5, 6)}, {'sides': (7, 8, 9)}]
TOL = 1e-9


def solve(sides=(8, 15, 17)):
    import math
    a, b, c = sides
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    r = area / s
    v = 2 * area / r
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(sides=(8, 15, 17)):
    import math
    a, b, c = sides                       # BC = a, CA = b, AB = c
    B, C = (0.0, 0.0), (float(a), 0.0)
    ax = (c * c - b * b + a * a) / (2 * a)
    A = (ax, math.sqrt(c * c - ax * ax))
    Oc = ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))
    def meet(P, d, U, W):
        e = (W[0] - U[0], W[1] - U[1])
        den = d[0] * e[1] - d[1] * e[0]
        t = ((U[0] - P[0]) * e[1] - (U[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])
    dirv = lambda U, W: (W[0] - U[0], W[1] - U[1])
    P = meet(Oc, dirv(A, C), A, B)
    Q = meet(Oc, dirv(A, C), B, C)
    M = meet(Oc, dirv(A, B), A, C)
    N = meet(Oc, dirv(A, B), B, C)
    R = meet(Oc, dirv(B, C), A, B)
    S_ = meet(Oc, dirv(B, C), A, C)
    per = lambda X, Y, Z: math.dist(X, Y) + math.dist(Y, Z) + math.dist(Z, X)
    v = per(Oc, P, R) + per(Oc, N, Q) + per(Oc, M, S_)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
