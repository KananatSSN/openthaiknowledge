"""ข้อ 1.26 — O equidistant from the vertices of an equilateral triangle is its centre: ∠BOC = 120° and ∠BAO = 30° (option 1).

The answer is (∠BOC, ∠BAO). ``n`` is the number of sides (3). ``check`` builds the triangle."""

PARAMS = {'n': 3}
ANSWER = (120.0, 30.0)
VARIANTS = [{'n': 4}, {'n': 5}, {'n': 6}]
NOTE = 'Variants put O at the centre of a regular n-gon; B and C are neighbours.'


def solve(n=3):
    return (360 / n, (180 - 360 / n) / 2)


def check(n=3):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    P = [(math.cos(math.pi / 2 + 2 * math.pi * k / n), math.sin(math.pi / 2 + 2 * math.pi * k / n)) for k in range(n)]
    Oc = (0.0, 0.0)
    A, B, C = P[0], P[1], P[2]
    return (round(ang(Oc, B, C), 9), round(ang(A, B, Oc), 9))
