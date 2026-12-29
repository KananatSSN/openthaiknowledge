"""ข้อ 96 — AB = AC, so x = (180 − 50)/2 = 65°.

``check`` puts A on an axis with tangent points of a unit circle. (∠ABD = 105° is not needed.)"""
import math

PARAMS = {'bac': 50}
ANSWER = 65
VARIANTS = [{'bac': 40}, {'bac': 72}, {'bac': 90}]


def solve(bac=50):
    return (180 - bac) / 2


def check(bac=50):
    d = 1 / math.sin(math.radians(bac / 2))
    x, y = 1 / d, math.sqrt(1 - 1 / (d * d))     # centre at the origin, A = (d, 0), B and C = (x, ±y)
    u, v = (d - x, y), (0.0, 2 * y)              # from C = (x, −y) to A and to B
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
