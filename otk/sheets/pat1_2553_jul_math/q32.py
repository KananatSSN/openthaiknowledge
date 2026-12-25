"""ข้อ 32 — 2x − 5y = −11 and x + 2y = 8 give w⃗ = (2, 3). Its angle with (5, 1) has cos θ = 13/√(13·26) = 1/√2, θ = 45°: 1 + 1 = 2.

``dots`` are the −11 and 8. ``check`` measures the directions."""
import math

PARAMS = {'dots': (-11, 8)}
ANSWER = 2
VARIANTS = [{'dots': (-3, 3)}, {'dots': (9, 0)}, {'dots': (4, 11)}]


def solve(dots):
    p, q = dots
    x, y = (2 * p + 5 * q) / 9, (2 * q - p) / 9
    t = abs(x * 1 - y * 5) / abs(5 * x + y)               # |cross| over |dot|
    return t + 2 * t / (1 + t * t)


def check(dots):
    # w by trial in ninths
    p, q = dots
    x, y = next((a / 9, b / 9) for a in range(-200, 201) for b in range(-200, 201)
                if 2 * a - 5 * b == 9 * p and a + 2 * b == 9 * q)
    t = abs(math.atan2(y, x) - math.atan2(1, 5))
    t = min(t, 2 * math.pi - t)
    t = min(t, math.pi - t)
    return math.tan(t) + math.sin(2 * t)
