"""ข้อ 11 — The overlap is always a quarter: 36/4.

``check`` measures the overlap for turned squares on a grid; s is the 6."""
from math import cos, radians, sin

PARAMS = {'s': 6}
ANSWER = 9
VARIANTS = [{'s': 4}]


def solve(s=6):
    return s * s / 4


def check(s=6):
    n, out = 300, set()
    for deg in (0, 20, 45, 70):
        u, v = cos(radians(deg)), sin(radians(deg))
        hit = 0
        for i in range(n):
            for j in range(n):
                x, y = (i + 0.5) / n - 0.5, (j + 0.5) / n - 0.5
                hit += x * u + y * v >= 0 and y * u - x * v >= 0
        out.add(round(hit / n / n * s * s, 1))
    return out.pop() if len(out) == 1 else None

