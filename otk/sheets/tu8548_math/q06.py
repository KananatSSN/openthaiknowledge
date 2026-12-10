"""ข้อ 6 — with ∠EAD = ∠EDA = 15°, EB = EC = BC (the classic 15° point), so ก holds; ∠ABE = ∠DCE = 30° (ข holds); ∠AEB = ∠DEC = 75°,
so ค (sum 120°) fails: option 2.

The answer is the option for ก, ข and ค. ``solve`` uses the law of cosines on triangle ABE; ``check`` places the square in
coordinates."""

PARAMS = {'alpha': 15.0}
ANSWER = 2
VARIANTS = [{'alpha': 20.0}, {'alpha': 10.0}, {'alpha': 30.0}]
NOTE = "The printed 'inside triangle ABCD' is read as inside the square."


def solve(alpha=15.0):
    import math
    a = math.radians(alpha)
    ae = 1 / (2 * math.cos(a))
    bae = math.pi / 2 - a
    be = math.sqrt(1 + ae * ae - 2 * ae * math.cos(bae))
    abe = math.degrees(math.acos((1 + be * be - ae * ae) / (2 * be)))
    aeb = 180 - abe - math.degrees(bae)
    g1 = abs(be - 1) < 1e-9
    g2 = abs(2 * abe - 60) < 1e-9
    g3 = abs(2 * aeb - 120) < 1e-9
    return {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4}.get((bool(g1), bool(g2), bool(g3)), 0)


def check(alpha=15.0):
    import math
    A, B, C, D = (0.0, 0.0), (0.0, 1.0), (1.0, 1.0), (1.0, 0.0)
    E = (0.5, 0.5 * math.tan(math.radians(alpha)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    g1 = abs(math.dist(E, B) - 1) < 1e-9 and abs(math.dist(E, C) - 1) < 1e-9
    g2 = abs(ang(B, A, E) + ang(C, D, E) - 60) < 1e-9
    g3 = abs(ang(E, A, B) + ang(E, D, C) - 120) < 1e-9
    return {(True, True, True): 1, (True, True, False): 2, (True, False, True): 3, (False, True, True): 4}.get((bool(g1), bool(g2), bool(g3)), 0)
