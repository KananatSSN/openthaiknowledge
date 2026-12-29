"""ข้อ 6 — Triangle ABD is equilateral and BD² = 30² + 50² + 30·50 = 4900, so AB = 70.

``check`` places C, B and D on the plane."""
import math

PARAMS = {'cb': 30, 'cd': 50}
ANSWER = 70
VARIANTS = [{'cb': 7, 'cd': 8}, {'cb': 16, 'cd': 19}, {'cb': 24, 'cd': 11}]


def solve(cb=30, cd=50):
    return math.sqrt(cb * cb + cd * cd + cb * cd)


def check(cb=30, cd=50):
    b, d = complex(cb, 0), cd * complex(math.cos(math.radians(120)), math.sin(math.radians(120)))
    a = b + (d - b) * complex(math.cos(math.radians(-60)), math.sin(math.radians(-60)))
    assert abs(abs(a - b) - abs(a - d)) < 1e-9
    return abs(a - b)
