"""ข้อ 15 — AD² = b² + a²/4 = 49 and BE² = a² + b²/4 = 16 add to (5/4)(a² + b²) = 65, so AB² = 52.

The answer is AB. ``check`` solves for a², b² and places the points."""

PARAMS = {'ad': 7, 'be': 4}
ANSWER = 52 ** 0.5
VARIANTS = [{'ad': 6}, {'be': 5}, {'ad': 9, 'be': 7}]
TOL = 1e-9


def solve(ad=7, be=4):
    return ((ad * ad + be * be) * 4 / 5) ** 0.5


def check(ad=7, be=4):
    import math
    import numpy as np
    a2, b2 = np.linalg.solve([[0.25, 1], [1, 0.25]], [ad * ad, be * be])
    A, B = (0.0, math.sqrt(b2)), (math.sqrt(a2), 0.0)
    return math.dist(A, B)
