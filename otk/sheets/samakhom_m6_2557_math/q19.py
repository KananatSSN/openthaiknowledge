"""ข้อ 19 — (x + 3)² + (y + 4)² = 900 = 18² + 24²: the largest x is 24 − 3 = 21.

``v`` is the 875. ``check`` tries all x and y."""
import math

PARAMS = {'v': 875}
ANSWER = 21
VARIANTS = [{'v': 600}, {'v': 144}, {'v': 200}]


def solve(v):
    x = math.isqrt(v + 25) - 3
    while x > 0:
        rest = v + 25 - (x + 3) ** 2
        if rest > 16 and math.isqrt(rest) ** 2 == rest:
            return x
        x -= 1
    return None


def check(v):
    return max((x for x in range(1, v) if x * x + 6 * x < v for y in range(1, v) if x * x + 6 * x + y * y + 8 * y == v), default=None)
