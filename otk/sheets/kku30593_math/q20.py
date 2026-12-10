"""ข้อ 20 — the same triangle: ½·7·5√2·sin 135° = 17.5.

The answer is the area. ``check`` uses Heron's formula."""

PARAMS = {'ac': 7.0, 'bc2': 50, 'ab': 13.0}
ANSWER = 17.5
VARIANTS = [{'ab': 5.0}, {'ab': 9.0}, {'ac': 1.0, 'ab': 7.5}]
TOL = 1e-9


def solve(ac=7.0, bc2=50, ab=13.0):
    import math
    bc = math.sqrt(bc2)
    C = math.acos((ac * ac + bc2 - ab * ab) / (2 * ac * bc))
    return ac * bc * math.sin(C) / 2


def check(ac=7.0, bc2=50, ab=13.0):
    import math
    a, b, c = ac, math.sqrt(bc2), ab
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))
