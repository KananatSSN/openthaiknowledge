"""ข้อ 21 — OB = OC makes ∠BOC = 180° − 2·20° = 140°, so ∠AOC = 360° − 74° − 140° = 146° and x = ∠CAO = (180° − 146°)/2 = 17°
(option 2).

The answer is x for ∠AOB and ∠OBC. ``check`` places A, B, C on the unit circle."""

from fractions import Fraction

PARAMS = {'aob': 74, 'obc': 20}
ANSWER = 17
VARIANTS = [{'aob': 80}, {'obc': 30}, {'aob': 60, 'obc': 25}]
TOL = 1e-2
NOTE = 'Read from the figure: A lower left, B lower right, C at the top, x = ∠CAO.'


def solve(aob=74, obc=20):
    boc = 180 - 2 * obc
    aoc = 360 - aob - boc
    return Fraction(180 - aoc, 2) if (180 - aoc) % 2 else (180 - aoc) // 2


def check(aob=74, obc=20):
    import math
    P = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    A, B = P(270 - aob / 2), P(270 + aob / 2)
    # C on the upper arc with angle OBC = obc
    best = None
    for i in range(1, 18000):
        t = (270 + aob / 2 + i / 100) % 360
        C = P(t)
        if math.isclose(t, 270 - aob / 2, abs_tol=1e-6):
            continue
        u, w = (-B[0], -B[1]), (C[0] - B[0], C[1] - B[1])
        ang = math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / math.hypot(*w)))
        if best is None or abs(ang - obc) < best[0]:
            best = (abs(ang - obc), C)
    C = best[1]
    u, w = (C[0] - A[0], C[1] - A[1]), (-A[0], -A[1])
    v = math.degrees(math.acos((u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
