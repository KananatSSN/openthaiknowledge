"""ข้อ 9 — the base angles add to 120°, so the bisectors meet at 180 − 60 = 120° facing the base and 240° facing the apex: 120° apart.

The answer is A − B. ``check`` builds the triangle and the bisectors."""

PARAMS = {'apex': 60.0}
ANSWER = 120.0
VARIANTS = [{'apex': 40.0}, {'apex': 80.0}, {'apex': 100.0}]
TOL = 1e-9


def solve(apex=60.0):
    B = 180 - (180 - apex) / 2
    return (360 - B) - B


def check(apex=60.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    b1 = (180 - apex) / 2 + 10                          # any base angles adding to 180 − apex
    b2 = 180 - apex - b1
    P, Q = (0.0, 0.0), (10.0, 0.0)
    d1 = (math.cos(math.radians(b1 / 2)), math.sin(math.radians(b1 / 2)))
    d2 = (-math.cos(math.radians(b2 / 2)), math.sin(math.radians(b2 / 2)))
    den = d1[0] * d2[1] - d1[1] * d2[0]
    t = ((Q[0] - P[0]) * d2[1] - (Q[1] - P[1]) * d2[0]) / den
    Ipt = (P[0] + t * d1[0], P[1] + t * d1[1])
    Bang = ang(Ipt, P, Q)
    return (360 - Bang) - Bang
