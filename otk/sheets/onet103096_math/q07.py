"""ข้อ 7 — The edges are 60 tan 45° = 60 and 60 tan 30° = 20√3 high, so the sign is 20(3 − √3) metres high.

``check`` halves an interval for each height."""
import math

PARAMS = {'far': 60, 'low': 30, 'high': 45}
ANSWER = 20 * (3 - math.sqrt(3))
VARIANTS = [{'far': 30}, {'high': 60}, {'far': 24, 'low': 45, 'high': 60}]


def solve(far=60, low=30, high=45):
    return far * (math.tan(math.radians(high)) - math.tan(math.radians(low)))


def check(far=60, low=30, high=45):
    def height(angle):
        lo, hi = 0.0, 100.0 * far
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if math.degrees(math.atan2(mid, far)) < angle else (lo, mid)
        return lo
    return height(high) - height(low)
