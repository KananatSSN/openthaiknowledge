"""ข้อ 6 — The tops are 10 tan 60° and 16 tan 60° above eye level: the difference is 6√3.

``check`` uses the sight lines, 10/cos 60° and 16/cos 60°."""
import math

PARAMS = {'near': 10, 'far': 16, 'angle': 60}
ANSWER = 6 * 3 ** 0.5
VARIANTS = [{'far': 20}, {'angle': 45}, {'angle': 30, 'near': 7}]


def solve(near=10, far=16, angle=60):
    return (far - near) * math.tan(math.radians(angle))


def check(near=10, far=16, angle=60):
    def rise(d):
        line = d / math.cos(math.radians(angle))
        return math.sqrt(line * line - d * d)
    return rise(far) - rise(near)
