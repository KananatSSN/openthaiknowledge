"""ข้อ 19 — c = 3 and 16/a² + 1/b² = 1 give b² = 9, so the focus is (4, 2) and the directrix y = −1:
(x − 4)² = 6(y − ½), that is x² − 8x − 6y + 19 = 0.

The centre is (h, k), P is the given point. The answer is (D, E, F) of x² + Dx + Ey + F = 0. ``check`` gets a from the
focal distances of P and reads the coefficients off the equal-distance condition."""
import math

PARAMS = {'P': (8, 0), 'centre': (4, -1), 'c': 3}
ANSWER = (-8, -6, 19)
VARIANTS = [{'P': (8, 1)}, {'c': 2}, {'P': (7, 2), 'centre': (2, 1), 'c': 4}]


def solve(P, centre, c):
    h, k = centre
    u, w = (P[0] - h) ** 2, (P[1] - k) ** 2
    m = u + w - c * c                                    # b⁴ − m b² − w c² = 0
    b = math.sqrt((m + math.sqrt(m * m + 4 * w * c * c)) / 2)
    return -2 * h, -2 * b, h * h + 2 * b * k + b * b


def check(P, centre, c):
    h, k = centre
    a = (math.dist(P, (h - c, k)) + math.dist(P, (h + c, k))) / 2
    b = math.sqrt(a * a - c * c)
    g = lambda x, y: (x - h) ** 2 + (y - k - b) ** 2 - (y - k) ** 2
    return g(1, 0) - g(0, 0) - 1, g(0, 1) - g(0, 0), g(0, 0)
