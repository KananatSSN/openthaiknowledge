"""ข้อ 22 — After 34² = 1156 s the robot is at (0, 34); then 34 to the right and 10 down: (34, 24).

``check`` walks step by step; t is the 1200."""
from math import isqrt

PARAMS = {'t': 1200}
ANSWER = 58
VARIANTS = [{'t': 1000}]


def solve(t=1200):
    k = isqrt(t)
    r = t - k * k
    a, b = (r, k) if r <= k else (k, 2 * k - r)
    return a + b


def check(t=1200):
    x = y = left = 0
    k = 1                                    # square number k: odd ones start on the x axis
    while True:
        dirs = ((1, 0, 1), (0, 1, k), (-1, 0, k)) if k % 2 else ((0, 1, 1), (1, 0, k), (0, -1, k))
        for dx, dy, n in dirs:
            for _ in range(n):
                x, y, left = x + dx, y + dy, left + 1
                if left == t:
                    return x + y
        k += 1

