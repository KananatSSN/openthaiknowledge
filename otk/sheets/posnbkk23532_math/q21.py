"""ข้อ 21 — with A = (0, 0), B = (6, 0), O₂ = (11, 0), O₃ = (17/2, 5√3/2) lies on C₂ and C₃ has radius 5; A's power for C₃ is |AO₃|² − 25 = 66 =
AE · AF, and AE = 33/7, so AF = 14.

The answer is AF for radii r₁ = 3 and r₂ = 5. ``solve`` uses the power of A; ``check`` intersects the circles in coordinates."""

PARAMS = {'r1': 3.0, 'r2': 5.0}
ANSWER = 14
VARIANTS = [{'r1': 2.0}, {'r2': 4.0}, {'r1': 4.0, 'r2': 6.0}]
TOL = 1e-4
NOTE = 'The paper says C₃ meets C₁ at B and F; the figure puts F on C₃ only, so the second common point is read as E, as the transcript does.'


def solve(r1=3.0, r2=5.0):
    import math
    B = (2 * r1, 0.0)
    O2 = (2 * r1 + r2, 0.0)
    O3 = ((B[0] + O2[0]) / 2, math.sqrt(r2 * r2 - (r2 / 2) ** 2))
    R3 = math.dist(O3, O2)
    power = O3[0] ** 2 + O3[1] ** 2 - R3 * R3
    # E on C1 and C3: radical line with C1 (centre (r1, 0), radius r1)
    O1 = (r1, 0.0)
    # circle C1: x^2 + y^2 - 2 r1 x = 0 ; C3: x^2 + y^2 - 2 O3x x - 2 O3y y + (O3x^2 + O3y^2 - R3^2) = 0
    # radical line: (2 O3x - 2 r1) x + 2 O3y y = power ; it passes B, so E is B reflected in the line O1 O3
    dx, dy = O3[0] - O1[0], O3[1] - O1[1]
    t = ((B[0] - O1[0]) * dx + (B[1] - O1[1]) * dy) / (dx * dx + dy * dy)
    foot = (O1[0] + t * dx, O1[1] + t * dy)
    E = (2 * foot[0] - B[0], 2 * foot[1] - B[1])
    v = power / math.hypot(*E)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(r1=3.0, r2=5.0):
    import math
    A = (0.0, 0.0)
    O1, O2 = (r1, 0.0), (2 * r1 + r2, 0.0)
    B = (2 * r1, 0.0)
    O3 = ((B[0] + O2[0]) / 2, math.sqrt(r2 * r2 - ((O2[0] - B[0]) / 2) ** 2))
    assert abs(math.dist(O3, O2) - r2) < 1e-12
    R3 = math.dist(O3, B)
    def hits(P, d, Oc, R):
        # points P + t d (t > 0) on circle (Oc, R)
        f = (P[0] - Oc[0], P[1] - Oc[1])
        a = d[0] ** 2 + d[1] ** 2
        b = 2 * (f[0] * d[0] + f[1] * d[1])
        c = f[0] ** 2 + f[1] ** 2 - R * R
        if b * b - 4 * a * c < 0:
            return []
        disc = math.sqrt(b * b - 4 * a * c)
        return sorted(t for t in ((-b - disc) / (2 * a), (-b + disc) / (2 * a)) if t > 1e-9)
    # E: the other common point of C1 and C3; scan the angle of the ray from A
    best = None
    for i in range(1, 200000):
        th = math.pi / 2 * i / 200000
        d = (math.cos(th), math.sin(th))
        e1 = hits(A, d, O1, r1)
        e3 = hits(A, d, O3, R3)
        if e1 and len(e3) == 2:
            gap = abs(e1[-1] - e3[0])
            if best is None or gap < best[0]:
                best = (gap, e3[1])
    v = best[1]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
