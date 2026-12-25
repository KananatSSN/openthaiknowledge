"""ข้อ 26 — the left side is 4a/3 and the right side is half a unit circle, π/2; a = 3π/8.

The interval is [−R, R] with R² in place of 1. ``check`` integrates both sides after x = R sin t."""
import math

PARAMS = {'R': 1}
ANSWER = 3 * math.pi / 8
VARIANTS = [{'R': 2}, {'R': 3}, {'R': 0.5}]


def solve(R):
    return 3 * math.pi / (8 * R)


def check(R):
    n = 200
    ts = [-math.pi / 2 + (k + 0.5) * math.pi / n for k in range(n)]
    left = sum((R * R - (R * math.sin(t)) ** 2) * R * math.cos(t) for t in ts) * math.pi / n
    left2 = sum((R * R - (R * math.sin(t)) ** 2) * R * math.cos(t) for t in
                (-math.pi / 2 + (k + 0.5) * math.pi / (2 * n) for k in range(2 * n))) * math.pi / (2 * n)
    left = (4 * left2 - left) / 3
    right = sum(math.sqrt(R * R - (R * math.sin(t)) ** 2) * R * math.cos(t) for t in ts) * math.pi / n
    return right / left
