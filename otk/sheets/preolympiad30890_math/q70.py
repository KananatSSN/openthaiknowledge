"""ข้อ 70 — The side is 14, the slant height √(24² + 7²) = 25, so 4·½·14·25 = 700 cm².

``check`` uses vectors: half the cross product of two slant edges."""
import math

PARAMS = {'area': 196, 'h': 24}
ANSWER = 700
VARIANTS = [{'area': 100, 'h': 12}, {'area': 36, 'h': 4}, {'area': 64, 'h': 7}]


def solve(area=196, h=24):
    a = math.sqrt(area)
    return 2 * a * math.hypot(h, a / 2)


def check(area=196, h=24):
    s = math.sqrt(area) / 2
    u, v = (s, s, -h), (s, -s, -h)
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return 4 * math.sqrt(sum(c * c for c in cross)) / 2
