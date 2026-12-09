"""ข้อ 3 — 2A + 3B = 1/150 and A + B = 1/400 tanks a minute give B = 1/600, so two B pumps take 300 minutes.

The answer is the time. ``e1``, ``e2`` are (pumps A, pumps B, minutes); ``ask`` the pumps used. ``solve`` uses Cramer's rule exactly;
``check`` numpy's solver."""

from fractions import Fraction

PARAMS = {'e1': (2, 3, 150), 'e2': (1, 1, 400), 'ask': (0, 2)}
ANSWER = 300
VARIANTS = [{'ask': (1, 0)}, {'ask': (1, 1)}, {'ask': (2, 2)}]


def solve(e1=(2, 3, 150), e2=(1, 1, 400), ask=(0, 2)):
    r1, r2 = Fraction(1, e1[2]), Fraction(1, e2[2])
    det = e1[0] * e2[1] - e1[1] * e2[0]
    A = (r1 * e2[1] - e1[1] * r2) / det
    B = (e1[0] * r2 - r1 * e2[0]) / det
    t = 1 / (ask[0] * A + ask[1] * B)
    return int(t) if t.denominator == 1 else float(t)


def check(e1=(2, 3, 150), e2=(1, 1, 400), ask=(0, 2)):
    import numpy as np
    A, B = np.linalg.solve([[e1[0], e1[1]], [e2[0], e2[1]]], [1 / e1[2], 1 / e2[2]])
    t = 1 / (ask[0] * A + ask[1] * B)
    return int(round(t)) if abs(t - round(t)) < 1e-6 else t
