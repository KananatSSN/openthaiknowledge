"""ข้อ 21 — the tangents at B and C meet at a point T below left; △TBC is isosceles, so ∠TBC = ∠TCB = 75° and x = ∠ABC = 180° − 75° =
105° (option 4).

The answer is x for the marked angle a between CB and the tangent at C. ``check`` builds the tangents in coordinates."""

PARAMS = {'a': 75}
ANSWER = 105
VARIANTS = [{'a': 60}, {'a': 50}, {'a': 80}]
TOL = 1e-2
NOTE = 'Read from the figure: the 75° is between CB and the extension of DC, so the tangents meet below B and C.'


def solve(a=75):
    return 180 - a


def check(a=75):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    # B at 180 deg; C found so that the angle between CB and the tangent ray toward the tangents' meeting point is a
    B = P(180)
    best = None
    for i in range(1, 18000):
        t = 180 + i / 100
        C = P(t)
        # tangents at B and C: x cos(th) + y sin(th) = 1 ; their meeting point
        th1, th2 = math.radians(180), math.radians(t)
        det = math.cos(th1) * math.sin(th2) - math.sin(th1) * math.cos(th2)
        if abs(det) < 1e-9:
            continue
        T = ((math.sin(th2) - math.sin(th1)) / det, (math.cos(th1) - math.cos(th2)) / det)
        e = abs(ang(C, B, T) - a)
        if best is None or e < best[0]:
            best = (e, C, T)
    _, C, T = best
    A = (2 * B[0] - T[0], 2 * B[1] - T[1])       # on the tangent at B, beyond B away from T
    v = ang(B, A, C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
