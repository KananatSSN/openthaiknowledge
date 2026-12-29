"""ข้อ 9 — tan 3x tan x + 1 = cos 2x/(cos 3x cos x) and 4cos² x − 3 = cos 3x/cos x, so f(x) = cos 2x/cos² x = 1 − tan² x ≤ 1, reached at x = 0.

``check`` scans the function."""
from math import cos, pi, tan

PARAMS = {'m': 1}                               # m·f(x)
ANSWER = 1
VARIANTS = [{'m': 2}]


def solve(m=1):
    return m


def check(m=1):
    best = -1e9
    for k in range(-1571, 1572):
        x = k / 1000
        if min(abs(cos(3 * x)), abs(cos(x))) > 1e-3:
            v = m * (tan(3 * x) * tan(x) + 1) * (4 * cos(x) ** 2 - 3)
            assert abs(v - m * (1 - tan(x) ** 2)) < 1e-4 * (1 + abs(v)) and -pi / 2 < x < pi / 2
            best = max(best, v)
    return best
