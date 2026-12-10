"""ข้อ 23 — ∠ADB = 38° makes arcs AB = BC = 76°; ∠ECB = 62° makes arc EAB = 124°, so arc EDC = 360° − 124° − 76° = 160° and
∠EBC = 80° (option 3).

The answer is ∠EBC for ∠ADB and ∠ECB with AB = BC. ``check`` places D and B, finds A from ∠ADB, reflects it to C, finds E from ∠ECB
and measures."""

PARAMS = {'adb': 38, 'ecb': 62}
ANSWER = 80
VARIANTS = [{'adb': 30}, {'ecb': 70}, {'adb': 40, 'ecb': 55}]
TOL = 1e-2
NOTE = 'Read from the figure: clockwise D (top), C, B (bottom), A, E, with AB = BC marked.'


def solve(adb=38, ecb=62):
    arc_ab = 2 * adb
    arc_eb = 2 * ecb
    return (360 - arc_eb - arc_ab) // 2 if (360 - arc_eb - arc_ab) % 2 == 0 else (360 - arc_eb - arc_ab) / 2


def check(adb=38, ecb=62):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    def ang(V, X, Y):
        u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
        return math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    B, D = P(270), P(85)
    A = min((abs(ang(D, P(t / 100), B) - adb), t / 100) for t in range(18001, 26999))[1]
    C = P(540 - A)
    A = P(A)
    E = min((abs(ang(C, P(t / 100), B) - ecb), P(t / 100)) for t in range(9001, 20000))[1]
    v = ang(B, E, C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
