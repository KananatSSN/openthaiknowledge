"""ข้อ 16 — (t + 3)² + 41 = 90 gives t = 4; OA × OB = (4, 12, 8) has length 4√14, so the area is 2√14.

``check`` uses Heron's formula."""
import math

PARAMS = {'k': 3}
ANSWER = 2 * math.sqrt(14)
VARIANTS = [{'k': 4}, {'k': 5}, {'k': 7}]


def solve(k=3):
    t = math.sqrt(10 * k * k - 41) - 3
    cross = (1 * 4 - 0 * -4, 0 * t - -3 * 4, -3 * -4 - 1 * t)
    return math.hypot(*cross) / 2


def check(k=3):
    A = (-3, 1, 0)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.dist(A, (t, -4, 4)) < k * math.sqrt(10) else (lo, t)
    a, b, c = math.dist((0, 0, 0), A), math.dist((0, 0, 0), (lo, -4, 4)), k * math.sqrt(10)
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))
