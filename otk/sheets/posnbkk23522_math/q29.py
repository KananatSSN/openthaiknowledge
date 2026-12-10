"""ข้อ 29 — DA, DB, DC are mutually perpendicular, so the sphere is the box's circumsphere: (2R)² = 12² + 16² + 5² = 425 and the surface is
4πR² = 425π.

The answer is the area divided by π. ``check`` solves for the centre through the four vertices."""

PARAMS = {'a': 12, 'b': 16, 'c': 5}
ANSWER = 425
VARIANTS = [{'c': 9}, {'a': 3, 'b': 4}, {'a': 1, 'b': 2, 'c': 2}]
TOL = 1e-9


def solve(a=12, b=16, c=5):
    return a * a + b * b + c * c


def check(a=12, b=16, c=5):
    import numpy as np
    P = [np.array(v, float) for v in ((a, 0, 0), (0, b, 0), (0, 0, c))]
    M = np.array([2 * p for p in P])
    rhs = np.array([p @ p for p in P])
    Oc = np.linalg.solve(M, rhs)
    v = float(4 * (Oc @ Oc))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
