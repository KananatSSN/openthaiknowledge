"""ข้อ 26 — A(0, 0), B(6, 0), C(6, 8), D(0, 8), E(0, 5), F(6, 4): DF and CE meet at G(18/7, 44/7), and AFGE has area 141/7.

The answer is the area. ``solve`` uses exact coordinates and the shoelace formula; ``check`` adds triangles AFE and FGE, with G found
by bisection."""

from fractions import Fraction

PARAMS = {'ae': 5, 'ed': 3, 'dc': 6}
ANSWER = 141 / 7
VARIANTS = [{'ae': 4, 'ed': 4}, {'dc': 10}, {'ae': 6, 'ed': 2, 'dc': 3}]
TOL = 1e-9


def solve(ae=5, ed=3, dc=6):
    h = ae + ed
    A, Fp, E = (0, 0), (dc, Fraction(h, 2)), (0, ae)
    # DF: y = h + (F_y − h) x/dc ; CE: y = ae + (h − ae) x/dc
    x = Fraction(h - ae) * dc / ((h - ae) - (Fp[1] - h))
    G = (x, ae + Fraction(h - ae, dc) * x)
    pts = [A, Fp, G, E]
    s = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
    v = abs(s) / 2
    return float(v)


def check(ae=5, ed=3, dc=6):
    h = ae + ed
    A, Fp, E = (0.0, 0.0), (float(dc), h / 2), (0.0, float(ae))
    f = lambda x: (h + (Fp[1] - h) * x / dc) - (ae + (h - ae) * x / dc)
    lo, hi = 0.0, float(dc)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
    G = (lo, ae + (h - ae) * lo / dc)
    tri = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    return tri(A, Fp, E) + tri(Fp, G, E)
