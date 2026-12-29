"""ข้อ 15 — h/10 = tan α and h/40 = tan(90° − α) = 1/tan α, so h² = 400 and h = 20 m.

``check`` halves an interval until the two angles add up to 90°."""
import math

PARAMS = {'near': 10, 'far': 40}
ANSWER = 20
VARIANTS = [{'far': 90}, {'near': 9, 'far': 25}]


def solve(near=10, far=40):
    return math.sqrt(near * far)


def check(near=10, far=40):
    low, high = 0.0, float(far)
    for _ in range(200):
        h = (low + high) / 2
        low, high = (h, high) if math.atan(h / near) + math.atan(h / far) < math.pi / 2 else (low, h)
    return low
