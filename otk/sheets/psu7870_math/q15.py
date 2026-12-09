"""ข้อ 15 — for a box p × q × r the face centres are ½√(q² + r²), ½√(p² + r²), ½√(p² + q²) apart: q² + r² = 100, p² + r² = 196,
p² + q² = 256, so p² = 176, q² = 80, r² = 20 and the volume is √281600 = 160√11.

The answer is the volume. ``solve`` adds the equations; ``check`` places the centres in coordinates and bisects on p."""

PARAMS = {'sides': (5, 7, 8)}
ANSWER = 160 * 11 ** 0.5
VARIANTS = [{'sides': (6, 7, 8)}, {'sides': (4, 5, 6)}, {'sides': (7, 8, 9)}]
TOL = 1e-6


def solve(sides=(5, 7, 8)):
    import math
    s1, s2, s3 = (4 * s * s for s in sides)
    tot = (s1 + s2 + s3) / 2
    return math.sqrt((tot - s1) * (tot - s2) * (tot - s3))


def check(sides=(5, 7, 8)):
    import math
    s1, s2, s3 = sides
    lo, hi = 0.0, 2 * min(s2, s3)
    for _ in range(200):
        p = (lo + hi) / 2
        q, r = math.sqrt(4 * s3 * s3 - p * p), math.sqrt(4 * s2 * s2 - p * p)
        M1, M2 = (p / 2, q / 2, 0.0), (p / 2, 0.0, r / 2)
        lo, hi = (p, hi) if math.dist(M1, M2) > s1 else (lo, p)
    p = lo
    q, r = math.sqrt(4 * s3 * s3 - p * p), math.sqrt(4 * s2 * s2 - p * p)
    return p * q * r
