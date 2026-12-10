"""ข้อ 42 — 135° angles on the short base AB = 4√2 make the legs slope at 45°, so CD = 4√2 + 8 and the area (8√2 + 8)/2 × 4 = 16 + 16√2.

The answer is the area. ``check`` uses the shoelace formula."""

PARAMS = {'ab': (4, 2), 'h': 4, 'ang': 135.0}
ANSWER = 38.62741699796952
VARIANTS = [{'h': 2}, {'ab': (6, 2)}, {'ang': 120.0}]
TOL = 1e-6
NOTE = '16 + 16√2 ≈ 38.63.'


def solve(ab=(4, 2), h=4, ang=135.0):
    import math
    AB = ab[0] * math.sqrt(ab[1])
    off = h / math.tan(math.radians(180 - ang))
    return (AB + AB + 2 * off) / 2 * h


def check(ab=(4, 2), h=4, ang=135.0):
    import math
    AB = ab[0] * math.sqrt(ab[1])
    t = math.radians(ang)
    A, B = (0.0, float(h)), (AB, float(h))
    # going down from A at the exterior direction
    D = (A[0] + h * math.cos(t) / math.sin(t), 0.0)
    C = (B[0] - h * math.cos(t) / math.sin(t), 0.0)
    P = [A, B, C, D]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
