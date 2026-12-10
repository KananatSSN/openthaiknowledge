"""ข้อ 15 — squares 12, 10, 8 side by side: the triangle from (0, 12), (12, 10) and (30, 0) has area 42.

The answer is the area. ``check`` counts lattice points (Pick's theorem)."""

from fractions import Fraction

PARAMS = {'s': (12, 10, 8)}
ANSWER = 42
VARIANTS = [{'s': (10, 8, 6)}, {'s': (12, 9, 6)}, {'s': (14, 10, 6)}]


def solve(s=(12, 10, 8)):
    a, b, c = s
    P, Q, R = (0, a), (a, b), (a + b + c, 0)
    v = Fraction(abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(s=(12, 10, 8)):
    import math
    a, b, c = s
    P = [(0, a), (a, b), (a + b + c, 0)]
    cross = lambda o, p, q: (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])
    inside = 0
    for x in range(0, a + b + c + 1):
        for y in range(0, a + 1):
            d = [cross(P[i], P[(i + 1) % 3], (x, y)) for i in range(3)]
            if all(v > 0 for v in d) or all(v < 0 for v in d):
                inside += 1
    boundary = sum(math.gcd(abs(P[i][0] - P[(i + 1) % 3][0]), abs(P[i][1] - P[(i + 1) % 3][1])) for i in range(3))
    v = Fraction(2 * inside + boundary - 2, 2)
    return int(v) if v.denominator == 1 else float(v)
