"""ข้อ 1.28 — AD = AE, BD = EC and ∠ADB = ∠AEC give ADB ≅ AEC, hence ABE ≅ ACD and ∠BAE = ∠CAD; nothing makes ABC equilateral
(statement 4 is the false one).

The answer is the false statement. ``h`` and the lengths define a sample figure. ``check`` measures sides and angles in coordinates."""

PARAMS = {'h': 5.0, 'de': 4.0, 'bd': 3.0}
ANSWER = 4
VARIANTS = [{'h': 3.0}, {'bd': 1.0}, {'de': 6.0, 'bd': 2.0}]


def solve(h=5.0, de=4.0, bd=3.0):
    import math
    # symmetric about the axis through A: all three congruences hold; ABC equilateral only if BC² = AB²
    bc = de + 2 * bd
    ab = math.hypot(bc / 2, h)
    sts = [True, True, True, abs(ab - bc) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(h=5.0, de=4.0, bd=3.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    A = (0.0, h)
    D, E = (-de / 2, 0.0), (de / 2, 0.0)
    B, C = (-de / 2 - bd, 0.0), (de / 2 + bd, 0.0)
    tri = lambda P, Q, R: sorted([round(math.dist(P, Q), 9), round(math.dist(Q, R), 9), round(math.dist(R, P), 9)])
    sts = [tri(A, D, B) == tri(A, E, C), tri(A, B, E) == tri(A, C, D), abs(ang(A, B, E) - ang(A, C, D)) < 1e-9,
           abs(math.dist(A, B) - math.dist(B, C)) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
