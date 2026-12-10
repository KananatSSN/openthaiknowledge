"""ข้อ 30 — ∠AED = 65° makes arc AE (through B) 130°; ∠CBA = 70° makes arc CA 140°; so arc EC is 90°. F lies on secant ACF and
the tangent at E: ∠AFD = ½(130° − 90°) = 20°.

The answer is ∠AFD. ``solve`` uses the arcs; ``check`` places the points on a circle, measures ∠CBA and ∠AED, and intersects the
lines with the tangent."""

PARAMS = {'aed': 65.0, 'cba': 70.0}
ANSWER = 20.0
VARIANTS = [{'aed': 70.0}, {'aed': 60.0, 'cba': 80.0}, {'aed': 75.0, 'cba': 60.0}]
TOL = 1e-6


def solve(aed=65.0, cba=70.0):
    return 2 * aed + cba - 180


def check(aed=65.0, cba=70.0):
    import math
    ae, ca = 2 * aed, 2 * cba
    ce = 360 - ae - ca
    pt = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    E, C, A = pt(0), pt(ce), pt(ce + ca)
    B = pt(ce + ca + ae / 2)

    def on_tangent(P, Q):                       # line PQ meets x = 1
        t = (1 - P[0]) / (Q[0] - P[0])
        return (1.0, P[1] + t * (Q[1] - P[1]))

    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))

    D, Fp = on_tangent(A, B), on_tangent(A, C)
    assert abs(ang(B, C, A) - cba) < 1e-6 and abs(ang(E, A, D) - aed) < 1e-6
    return ang(Fp, A, D)
