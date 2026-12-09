"""ข้อ 40 — A → P → Q → A has length A′P + PQ + QA″ ≥ A′A″, with equality only for P, Q on A′A″, i.e. D and E: option 1.

The answer is the shortest route's option. ``A`` and ``m2`` (a point and a direction of M₂) fix the figure; M₁ is x = 0. ``solve``
picks the route through the points on A′A″; ``check`` measures every route in coordinates."""

PARAMS = {'A': (3.0, 0.0), 'm2': ((0.0, -5.0), (1.0, 0.8))}
ANSWER = 1
VARIANTS = [{'A': (2.0, 1.0)}, {'m2': ((0.0, -4.0), (1.0, 1.2))}, {'A': (4.0, -1.0), 'm2': ((-1.0, -6.0), (1.0, 0.6))}]


def solve(A=(3.0, 0.0), m2=((0.0, -5.0), (1.0, 0.8))):
    routes = (("D", "E"), ("D", "F"), ("C", "E"), ("C", "F"), ("B", "F"))
    on_line = {"D", "E"}                              # the points of M1, M2 on A′A″
    good = [i + 1 for i, r in enumerate(routes) if set(r) == on_line]
    return good[0]


def check(A=(3.0, 0.0), m2=((0.0, -5.0), (1.0, 0.8))):
    import math
    P0, d = m2
    L = math.hypot(*d)
    d = (d[0] / L, d[1] / L)

    def refl2(P):
        w = (P[0] - P0[0], P[1] - P0[1])
        k = w[0] * d[0] + w[1] * d[1]
        foot = (P0[0] + k * d[0], P0[1] + k * d[1])
        return (2 * foot[0] - P[0], 2 * foot[1] - P[1]), foot

    def cross_m2(P, Q):
        e = (Q[0] - P[0], Q[1] - P[1])
        den = e[0] * d[1] - e[1] * d[0]
        t = ((P0[0] - P[0]) * d[1] - (P0[1] - P[1]) * d[0]) / den
        return (P[0] + t * e[0], P[1] + t * e[1])

    A1 = (-A[0], A[1])
    A2, Fp = refl2(A)
    t = -A1[0] / (A2[0] - A1[0])
    D = (0.0, A1[1] + t * (A2[1] - A1[1]))
    E = cross_m2(A1, A2)
    C = (0.0, A[1])
    B = (0.0, A[1] + 2.0)
    pts = {"B": B, "C": C, "D": D, "E": E, "F": Fp}
    routes = (("D", "E"), ("D", "F"), ("C", "E"), ("C", "F"), ("B", "F"))
    lens = [math.dist(A, pts[p]) + math.dist(pts[p], pts[q]) + math.dist(pts[q], A) for p, q in routes]
    return lens.index(min(lens)) + 1
