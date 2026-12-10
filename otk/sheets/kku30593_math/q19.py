"""ข้อ 19 — AC = 7, BC = 5√2, AB = 13: cos C = (49 + 50 − 169)/(2·7·5√2) = −1/√2, C = 135°.

The answer is C. ``check`` builds the triangle from its sides and measures."""

PARAMS = {'ac': 7.0, 'bc2': 50, 'ab': 13.0}
ANSWER = 135.0
VARIANTS = [{'ab': 5.0}, {'ab': 9.0}, {'ac': 1.0, 'ab': 7.5}]
TOL = 1e-9


def solve(ac=7.0, bc2=50, ab=13.0):
    import math
    bc = math.sqrt(bc2)
    return math.degrees(math.acos((ac * ac + bc2 - ab * ab) / (2 * ac * bc)))


def check(ac=7.0, bc2=50, ab=13.0):
    import math
    x = (ac * ac + bc2 - ab * ab) / (2 * ac)
    B = (x, math.sqrt(bc2 - x * x))
    return math.degrees(math.atan2(B[1], B[0]))
