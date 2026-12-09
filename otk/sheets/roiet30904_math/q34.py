"""ข้อ 34 — AB ∥ EF with C between them on the left, D on EF: the zigzag gives ∠BCD = ∠ABC + ∠FDC, so "ABC + FDC ≠ BCD" is false and, for a
general figure, ABC = BCD and FDC = DCB are false too: none is right (option 4).

The answer is the true option. ``solve`` uses the zigzag rule; ``check`` measures the angles on a drawn figure.
"""

import math

PARAMS = {"C": (-3.0, 1.2)}
ANSWER = 4
VARIANTS = [{"C": (-2.0, 2.0)}, {"C": (-5.0, 0.5)}, {"C": (-1.0, 2.5)}]


def _ang(P, Q, R):
    u, v = (P[0] - Q[0], P[1] - Q[1]), (R[0] - Q[0], R[1] - Q[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))))


def _pick(abc, fdc, bcd):
    claims = {1: not math.isclose(abc + fdc, bcd), 2: math.isclose(abc, bcd), 3: math.isclose(fdc, bcd)}
    true = [k for k, v in claims.items() if v]
    return 4 if not true else (true[0] if len(true) == 1 else tuple(true))


def solve(C=(-3.0, 1.2)):
    B, D = (2.0, 3.0), (1.0, 0.0)
    abc = math.degrees(math.atan2(B[1] - C[1], B[0] - C[0]))        # with BA pointing left, ∠ABC is the slope of CB
    fdc = math.degrees(math.atan2(C[1] - D[1], D[0] - C[0]))        # with DF pointing left, ∠FDC is the slope of DC
    return _pick(abc, fdc, abc + fdc)


def check(C=(-3.0, 1.2)):
    A, B, F, D = (-6.0, 3.0), (2.0, 3.0), (-6.0, 0.0), (1.0, 0.0)
    return _pick(_ang(A, B, C), _ang(F, D, C), _ang(B, C, D))
