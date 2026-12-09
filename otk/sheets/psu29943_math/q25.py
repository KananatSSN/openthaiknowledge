"""ข้อ 25 — regular hexagon ABCDEF; CD and FE extended meet at G (so EDG is equilateral, outside the hexagon); AG crosses DE at H
with AH/HG = 2.

The answer is AH/HG. ``s`` is the side. ``solve`` uses coordinates; ``check`` rotates the figure and finds H by bisection."""

PARAMS = {'s': 1.0}
ANSWER = 2.0
VARIANTS = [{'s': 2.0}, {'s': 3.5}, {'s': 0.4}]
TOL = 1e-9


def solve(s=1.0):
    import math
    P = [(s * math.cos(math.radians(60 * k)), s * math.sin(math.radians(60 * k))) for k in range(6)]
    A, B, C, D, E, Fp = P

    def meet(p1, p2, p3, p4):
        d1, d2 = (p2[0] - p1[0], p2[1] - p1[1]), (p4[0] - p3[0], p4[1] - p3[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((p3[0] - p1[0]) * d2[1] - (p3[1] - p1[1]) * d2[0]) / den
        return (p1[0] + t * d1[0], p1[1] + t * d1[1])

    G = meet(C, D, Fp, E)
    H = meet(A, G, D, E)
    return math.dist(A, H) / math.dist(H, G)


def check(s=1.0):
    import math
    rot = math.radians(17)
    P = [(s * math.cos(math.radians(60 * k) + rot), s * math.sin(math.radians(60 * k) + rot)) for k in range(6)]
    A, B, C, D, E, Fp = P
    # G: on line CD beyond D at the point also on line FE
    lo, hi = 1.0, 10.0
    cross = lambda P1, P2, Q: (P2[0] - P1[0]) * (Q[1] - P1[1]) - (P2[1] - P1[1]) * (Q[0] - P1[0])
    at = lambda t: (C[0] + t * (D[0] - C[0]), C[1] + t * (D[1] - C[1]))
    sgn = cross(Fp, E, at(lo)) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (cross(Fp, E, at(m)) > 0) == sgn else (lo, m)
    G = at(lo)
    lo, hi = 0.0, 1.0
    at2 = lambda t: (A[0] + t * (G[0] - A[0]), A[1] + t * (G[1] - A[1]))
    sgn = cross(D, E, at2(lo)) > 0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (cross(D, E, at2(m)) > 0) == sgn else (lo, m)
    return lo / (1 - lo)
