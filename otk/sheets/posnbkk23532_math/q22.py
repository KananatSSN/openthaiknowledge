"""ข้อ 22 — in right triangle GDB the median DM = 5 makes GB = 10 and DB = 6, so AB = 10; triangle EFG has sides perpendicular to those of
ABC, so it is similar with FG ↔ AB: its perimeter is (10 + 14 + 16)·2/10 = 8.

The answer is the perimeter. ``check`` builds the perpendiculars and measures EFG."""

PARAMS = {'ac': 16, 'bc': 14, 'fg': 2, 'gd': 8, 'ad': 4, 'md': 5}
ANSWER = 8
VARIANTS = [{'fg': 3}, {'md': 10, 'gd': 16}, {'ac': 13, 'bc': 11}]
TOL = 1e-9


def solve(ac=16, bc=14, fg=2, gd=8, ad=4, md=5):
    import math
    db = math.sqrt((2 * md) ** 2 - gd * gd)
    ab = ad + db
    v = (ab + ac + bc) * fg / ab
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(ac=16, bc=14, fg=2, gd=8, ad=4, md=5):
    import math
    db = math.sqrt((2 * md) ** 2 - gd * gd)
    ab = ad + db
    A, B = (0.0, 0.0), (ab, 0.0)
    cx = (ac * ac - bc * bc + ab * ab) / (2 * ab)
    C = (cx, math.sqrt(ac * ac - cx * cx))
    D = (float(ad), 0.0)
    G, Fp = (D[0], float(gd)), (D[0], float(gd + fg))
    def perp_line(P, U, W):
        # line through P perpendicular to UW, as (point, direction)
        d = (W[0] - U[0], W[1] - U[1])
        return P, (-d[1], d[0])
    (P1, d1), (P2, d2) = perp_line(Fp, A, C), perp_line(G, B, C)
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((P2[0] - P1[0]) * d2[1] - (P2[1] - P1[1]) * d2[0]) / den
    E = (P1[0] + t * d1[0], P1[1] + t * d1[1])
    v = math.dist(E, Fp) + math.dist(Fp, G) + math.dist(G, E)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
