"""ข้อ 3 — √(25 − x²) runs from 0 to 3, so 4 ≤ |x| ≤ 5 and 4 ≤ y ≤ 85: [−5, −4] ∪ [4, 85], and the ends add to 80.

``r`` and ``s`` are the 5 and 3. ``check`` marks points of the relation and joins those that are close together."""
import math

PARAMS = {'r': 5, 's': 3}
ANSWER = 80
VARIANTS = [{'s': 4}, {'r': 10, 's': 6}, {'r': 13, 's': 5}]


def solve(r, s):
    x = math.sqrt(r * r - s * s)
    assert r <= 4 + s ** 4 and 4 <= r
    return -r - x + min(x, 4) + 4 + s ** 4


def check(r, s):
    points = []
    for k in range(20001):
        v = s * k / 20000
        x = math.sqrt(r * r - v * v)
        points += [x, -x, 4 + (s - v) ** 4]
    points.sort()
    ends = [points[0], points[-1]]
    for a, b in zip(points, points[1:]):
        if b - a > 0.6:
            ends += [a, b]
    return sum(ends) if len(ends) == 4 else None
