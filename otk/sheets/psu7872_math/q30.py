"""ข้อ 30 — walking round the pentagon turning 60° at A, B, D, E (120° corners) and 120° at C (60°): the sides close when BC = 10 and
CD = 11, so BC + CD = 21.

The answer is BC + CD. ``solve`` solves the closing equations exactly; ``check`` uses numpy's least squares on the direction
vectors."""

from fractions import Fraction

PARAMS = {'ab': 5, 'de': 4, 'ea': 6}
ANSWER = 21
VARIANTS = [{'ab': 7}, {'de': 2}, {'ea': 3, 'ab': 4}]


def solve(ab=5, de=4, ea=6):
    # directions 0°, 60°, 180°, 240°, 300° for AB, BC, CD, DE, EA
    # x: ab + x/2 − y − de/2 + ea/2 = 0 ; y: (√3/2)(x − de − ea) = 0
    x = Fraction(de + ea)
    y = ab + x / 2 - Fraction(de, 2) + Fraction(ea, 2)
    v = x + y
    return int(v) if v.denominator == 1 else float(v)


def check(ab=5, de=4, ea=6):
    import math
    import numpy as np
    d = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (0, 60, 180, 240, 300)]
    M = np.array([[d[1][0], d[2][0]], [d[1][1], d[2][1]]])
    rhs = -np.array([ab * d[0][0] + de * d[3][0] + ea * d[4][0], ab * d[0][1] + de * d[3][1] + ea * d[4][1]])
    x, y = np.linalg.lstsq(M, rhs, rcond=None)[0]
    v = float(x + y)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
