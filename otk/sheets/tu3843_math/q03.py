"""ข้อ 3 — the inscribed 14° makes arc P₁T = 28°; the chord angles 34° and 67° give arcs P₂L = 40° and P₁R = 94°; then x = ½(arc RP₂L) =
63° and y = ½(arc TP₁L) = 84°: 2x − y = 42.

The answer is 2x − y. P₁P₂ is the diameter, T the top point, R the right point, L the lower-left point. ``check`` places the points
on a unit circle and measures every angle."""

PARAMS = {'a14': 14.0, 'a34': 34.0, 'a67': 67.0}
ANSWER = 42.0
VARIANTS = [{'a14': 12.0}, {'a34': 36.0}, {'a67': 70.0}]
TOL = 1e-6
NOTE = 'The figure is read as the transcript describes it.'


def solve(a14=14.0, a34=34.0, a67=67.0):
    p1t = 2 * a14
    p2l = 2 * a34 - p1t
    p1r = 2 * a67 - p2l
    x = (180 - p1r + p2l) / 2
    y = (p1t + 180 - p2l) / 2
    return 2 * x - y


def check(a14=14.0, a34=34.0, a67=67.0):
    import math
    p1t = 2 * a14
    p2l = 2 * a34 - p1t
    p1r = 2 * a67 - p2l
    # clockwise from P1 at angle 135°
    pt = lambda d: (math.cos(math.radians(135 - d)), math.sin(math.radians(135 - d)))
    P1, T, R, P2, L = pt(0), pt(p1t), pt(p1r), pt(180), pt(180 + p2l)
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    def meet(P, Q, U, W):
        d1, d2 = (Q[0] - P[0], Q[1] - P[1]), (W[0] - U[0], W[1] - U[1])
        den = d1[0] * d2[1] - d1[1] * d2[0]
        t = ((U[0] - P[0]) * d2[1] - (U[1] - P[1]) * d2[0]) / den
        return (P[0] + t * d1[0], P[1] + t * d1[1])
    assert abs(ang(L, P1, T) - a14) < 1e-6
    X1 = meet(L, T, P1, P2)
    assert abs(ang(X1, P1, T) - a34) < 1e-6
    X2 = meet(L, R, P1, P2)
    assert abs(ang(X2, P2, L) - a67) < 1e-6
    return 2 * ang(T, L, R) - ang(R, T, L)
