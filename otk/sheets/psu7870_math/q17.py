"""ข้อ 17 — the fold BC meets the ribbon's edge at 60° (∠ABC = 120° outside), so ABC is equilateral with height 1: side 2/√3 and area
1/√3.

The answer is the area. ``w`` is the width, ``abc`` the marked angle. ``solve`` uses w²/(2 sin 2φ), half the crossing strips' parallelogram; ``check`` reflects the lower edge in
the fold and intersects it with the upper edge."""

PARAMS = {'w': 1.0, 'abc': 120.0}
ANSWER = 1 / 3 ** 0.5
VARIANTS = [{'abc': 135.0}, {'w': 2.0}, {'abc': 150.0}]
TOL = 1e-9


def solve(w=1.0, abc=120.0):
    import math
    return w * w / (2 * math.sin(math.radians(2 * (180 - abc))))


def check(w=1.0, abc=120.0):
    import math
    phi = math.radians(180 - abc)
    B = (0.0, w)
    C = (-w / math.tan(phi), 0.0)                 # the fold from B down to the lower edge at angle phi
    d = 2 * phi                                   # the lower edge (direction 0) reflected in the fold
    s = w / math.sin(d)
    A = (C[0] + s * math.cos(d), w)
    return abs(A[0] - B[0]) * w / 2
