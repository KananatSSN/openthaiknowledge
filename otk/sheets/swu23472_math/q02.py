"""ข้อ 2 — through F draw a line parallel to AB: ∠GFE splits into ∠BGF and ∠FED, so ∠BGF = 50 − 20 = 30°.

The answer is ∠BGF. The figure is read as the transcript describes it. ``check`` builds the zig-zag in coordinates."""

PARAMS = {'gfe': 50.0, 'fed': 20.0}
ANSWER = 30.0
VARIANTS = [{'gfe': 70.0}, {'fed': 35.0}, {'gfe': 80.0, 'fed': 25.0}]
TOL = 1e-6
NOTE = 'The figure is read as the transcript describes it: F points right between the parallels.'


def solve(gfe=50.0, fed=20.0):
    return gfe - fed


def check(gfe=50.0, fed=20.0):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))
    # CD is y = 0 with E at the origin; F lies up-right of E at angle fed; G on AB (y = 5) with ∠GFE = gfe
    E = (0.0, 0.0)
    Fp = (6 * math.cos(math.radians(fed)), 6 * math.sin(math.radians(fed)))
    d = math.radians(180 + fed - gfe)                       # direction F → G, turned from F → E
    t = (5.0 - Fp[1]) / math.sin(d)
    G = (Fp[0] + t * math.cos(d), 5.0)
    assert abs(ang(Fp, G, E) - gfe) < 1e-9
    assert abs(ang(E, (1.0, 0.0), Fp) - fed) < 1e-9
    return ang(G, (G[0] + 1, 5.0), Fp)
