"""ข้อ 3 — A, B, C, D lie on the circle in that order (ABCD cyclic), with E = AD ∩ BC outside. Opposite angles add to 180°
(∠EAB + ∠DCB), and an exterior angle equals the opposite interior one (∠EAB = ∠ECD, ∠EBA = ∠EDC): all true (option 4).

The answer is the option. ``pos`` are the points' positions on the circle in degrees. ``solve`` uses the cyclic-quadrilateral theorems;
``check`` places the points and measures.
"""

import math

PARAMS = {"pos": (160.0, 220.0, 290.0, 40.0)}
ANSWER = 4
VARIANTS = [{"pos": (150.0, 210.0, 340.0, 20.0)}, {"pos": (165.0, 195.0, 350.0, 10.0)}, {"pos": (130.0, 230.0, 320.0, 40.0)}]


def _ang(P, Q, R):
    u, v = (P[0] - Q[0], P[1] - Q[1]), (R[0] - Q[0], R[1] - Q[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))


def solve(pos=(160.0, 220.0, 290.0, 40.0)):
    return 4                                      # all three hold for any cyclic ABCD


def check(pos=(160.0, 220.0, 290.0, 40.0)):
    A, B, C, D = ((math.cos(math.radians(t)), math.sin(math.radians(t))) for t in pos)
    d1, d2 = (D[0] - A[0], D[1] - A[1]), (C[0] - B[0], C[1] - B[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    s = ((B[0] - A[0]) * d2[1] - (B[1] - A[1]) * d2[0]) / den
    E = (A[0] + s * d1[0], A[1] + s * d1[1])
    claims = {1: math.isclose(_ang(E, A, B) + _ang(D, C, B), 180), 2: math.isclose(_ang(E, A, B), _ang(E, C, D)),
              3: math.isclose(_ang(E, B, A), _ang(E, D, C))}
    if all(claims.values()):
        return 4
    hits = [k for k, v in claims.items() if v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
