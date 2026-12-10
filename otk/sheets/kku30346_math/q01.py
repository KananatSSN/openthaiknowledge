"""ข้อ 1 — AB = 3, AC = 4, ∠A = 60°: area ½·3·4·sin 60° = 3√3.

The answer is the area. ``solve`` uses ½bc sin A; ``check`` builds the triangle in coordinates and uses the shoelace formula."""

PARAMS = {'b': 3, 'c': 4, 'A': 60.0}
ANSWER = 3 * 3 ** 0.5
VARIANTS = [{'A': 30.0}, {'b': 5}, {'c': 10, 'A': 120.0}]
TOL = 1e-9


def solve(b=3, c=4, A=60.0):
    import math
    return b * c * math.sin(math.radians(A)) / 2


def check(b=3, c=4, A=60.0):
    import math
    P, Q, R = (0.0, 0.0), (float(b), 0.0), (c * math.cos(math.radians(A)), c * math.sin(math.radians(A)))
    return abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
