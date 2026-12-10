"""ข้อ 25 — DE ∥ AB with DC/AC = 2/3: DEC ~ ABC with ratio 2/3, so the area ratio is 4/9, not 2/3; ∠ABC = ∠DEC = 180° − 40° − 70° = 70°;
ABC has angles 70°, 70°, 40°, isosceles. The false statement is option 1.

The answer is the false option (a tuple if several). ``solve`` chases angles and squares the ratio; ``check`` builds the triangles in
coordinates.
"""

import math

PARAMS = {"ratio": (2, 3), "C": 40.0, "edc": 70.0}
ANSWER = 1
VARIANTS = [{"C": 50.0, "edc": 65.0}, {"ratio": (1, 2)}, {"edc": 60.0}]


def _false(c):
    bad = [k for k, v in c.items() if not v]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else None)


def solve(ratio=(2, 3), C=40.0, edc=70.0):
    k = ratio[0] / ratio[1]
    A, B = edc, 180 - C - edc
    return _false({1: math.isclose(k * k, 2 / 3), 2: math.isclose(B, 70), 3: True,
                   4: math.isclose(A, B) or math.isclose(A, C) or math.isclose(B, C)})


def check(ratio=(2, 3), C=40.0, edc=70.0):
    Cp = (0.0, 0.0)
    A = (10.0, 0.0)
    a_ang = edc
    b_ang = 180 - C - a_ang
    CB = 10.0 * math.sin(math.radians(a_ang)) / math.sin(math.radians(b_ang))
    B = (CB * math.cos(math.radians(C)), CB * math.sin(math.radians(C)))
    k = ratio[0] / ratio[1]
    D, E = (k * A[0], k * A[1]), (k * B[0], k * B[1])
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2

    def ang(P, Q, R):
        u, v = (P[0] - Q[0], P[1] - Q[1]), (R[0] - Q[0], R[1] - Q[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))

    sides = sorted((math.dist(A, B), math.dist(B, Cp), math.dist(Cp, A)))
    sim = all(math.isclose(x, y) for x, y in zip(sorted((ang(B, A, Cp), ang(A, B, Cp), ang(A, Cp, B))),
                                                  sorted((ang(E, D, Cp), ang(D, E, Cp), ang(D, Cp, E)))))
    return _false({1: math.isclose(area(D, E, Cp) / area(A, B, Cp), 2 / 3), 2: math.isclose(ang(A, B, Cp), 70), 3: sim,
                   4: math.isclose(sides[0], sides[1]) or math.isclose(sides[1], sides[2])})
