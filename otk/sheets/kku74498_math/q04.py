"""ข้อ 4 — the circle about A through D (radius 5) meets AC extended at E, 5 from A; D is (3, 4), so DE = √((5 − 3)² + 4²) = 2√5.

The answer is DE. ``check`` places the points in coordinates."""

PARAMS = {'ab': 4, 'ac': 3}
ANSWER = 2 * 5 ** 0.5
VARIANTS = [{'ab': 12, 'ac': 5}, {'ab': 8, 'ac': 6}, {'ab': 5, 'ac': 12}]
TOL = 1e-9


def solve(ab=4, ac=3):
    r = (ab * ab + ac * ac) ** 0.5
    return ((r - ac) ** 2 + ab * ab) ** 0.5


def check(ab=4, ac=3):
    import math
    A, D = (0.0, 0.0), (float(ac), float(ab))
    E = (math.dist(A, D), 0.0)
    return math.dist(D, E)
