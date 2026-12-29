"""ข้อ 63 — 16² + 30² = 34², so the area is 240 and DE cuts off a quarter: 180 are left.

``check`` places the triangle and uses the shoelace formula."""
import math

PARAMS = {'ac': 16, 'cb': 30, 'ab': 34}
ANSWER = 180
VARIANTS = [{'ac': 6, 'cb': 8, 'ab': 10}, {'ac': 13, 'cb': 15, 'ab': 14}, {'ac': 10, 'cb': 24, 'ab': 26}]


def solve(ac=16, cb=30, ab=34):
    s = (ac + cb + ab) / 2
    return 0.75 * math.sqrt(s * (s - ac) * (s - cb) * (s - ab))


def check(ac=16, cb=30, ab=34):
    x = (ac * ac + ab * ab - cb * cb) / (2 * ab)
    y = math.sqrt(ac * ac - x * x)
    P = [(ab, 0), (x, y), (x / 2, y / 2), (ab / 2, 0)]
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
