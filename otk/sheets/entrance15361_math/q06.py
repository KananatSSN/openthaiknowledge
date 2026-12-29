"""ข้อ 6 — perpendicular gives a; b and c are the parts of w along the two perpendicular vectors; then cos²θ = b²/(b² + c²).

``check`` solves the two equations for b and c and measures the angle."""
from math import atan2, cos

PARAMS = {'u': (1, 4), 'k': -8, 'w': (5, 3)}
ANSWER = 0.8
VARIANTS = [{'w': (1, 1)}, {'u': (1, 2), 'k': -4, 'w': (3, 1)}]


def solve(u=(1, 4), k=-8, w=(5, 3)):
    a = -u[0] * k / u[1]
    b = (w[0] * u[0] + w[1] * u[1]) / (u[0] ** 2 + u[1] ** 2)
    c = (w[0] * k + w[1] * a) / (k * k + a * a)
    return b * b / (b * b + c * c)


def check(u=(1, 4), k=-8, w=(5, 3)):
    a = -u[0] * k / u[1]
    d = u[0] * a - k * u[1]
    b, c = (w[0] * a - k * w[1]) / d, (u[0] * w[1] - w[0] * u[1]) / d
    return cos(atan2(c, b)) ** 2
