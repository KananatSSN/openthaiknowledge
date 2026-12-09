"""ข้อ 16 — B is the centre and BD = 25 the radius; E is on the circle along BC, so E is 25 from B on that line and
DE = √(24² + (25 − 7)²) = 30.

The answer is DE. ``check`` places the points in coordinates."""

PARAMS = {'ab': 24, 'bc': 7}
ANSWER = 30.0
VARIANTS = [{'ab': 12, 'bc': 5}, {'ab': 15, 'bc': 8}, {'ab': 40, 'bc': 9}]
TOL = 1e-9
NOTE = "Uses the figure's AB = 24, BC = 7, as item 15."


def solve(ab=24, bc=7):
    r = (ab * ab + bc * bc) ** 0.5
    return (ab * ab + (r - bc) ** 2) ** 0.5


def check(ab=24, bc=7):
    import math
    B = (0.0, 0.0)
    D = (float(ab), float(bc))
    r = math.dist(B, D)
    E = (0.0, r)
    return math.dist(D, E)
