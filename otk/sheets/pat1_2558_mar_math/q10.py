"""ข้อ 10 — (x − 2)²/16 − (y + 1)²/9 = 1 has centre (2, −1) and foci (7, −1), (−3, −1). L is x + 2y = 0 and each focus is √5 away:
2√5.

The curve is 16y² − 9x² + Dx + Ey + F = 0. ``check`` finds the vertices on the axes of the curve and tests the focal
property at another point."""
import math

PARAMS = {'D': 36, 'E': 32, 'F': 124}
ANSWER = 2 * math.sqrt(5)
VARIANTS = [{'F': 268}, {'D': 18}, {'F': -164}]


def solve(D, E, F):
    h, v = D / 18, -E / 32
    m = F + 9 * h * h - 16 * v * v                       # 9(x − h)² − 16(y − v)² = m
    c = math.sqrt(abs(m)) * 5 / 12
    return 2 * c * abs(v if m > 0 else h) / math.hypot(h, v)


def check(D, E, F):
    g = lambda x, y: 16 * y * y - 9 * x * x + D * x + E * y + F
    h, v = (g(1, 0) - g(-1, 0)) / 36, -(g(0, 1) - g(0, -1)) / 64
    k = g(h, v)
    across = k > 0                                       # the vertices are on the line y = v
    a = math.sqrt(abs(k) / (9 if across else 16))
    c = a * (5 / 4 if across else 5 / 3)
    foci = [(h - c, v), (h + c, v)] if across else [(h, v - c), (h, v + c)]
    x = h + 2 * a if across else h + a
    b, q = E, 4 * 16 * (-9 * x * x + D * x + F)
    p = (x, (-b + math.sqrt(b * b - q)) / 32)
    assert abs(abs(math.dist(p, foci[0]) - math.dist(p, foci[1])) - 2 * a) < 1e-9
    return sum(abs(v * x - h * y) for x, y in foci) / math.hypot(h, v)
