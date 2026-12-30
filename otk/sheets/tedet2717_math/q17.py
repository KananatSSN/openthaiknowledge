"""ข้อ 17 — Five joints along 15 cm sides: 6 · 37 − 5 · 30.

``check`` measures a fan, a strip and the ring round one point; n is the number of tiles."""
import math

PARAMS = {'n': 6}
ANSWER = 72
VARIANTS = [{'n': 4}]


def solve(n=6):
    return n * (15 + 15 + 7) - 2 * (n - 1) * 15


def check(n=6):
    turn = 2 * math.asin(3.5 / 15)
    fan = [0] + [15 * complex(math.cos(k * turn), math.sin(k * turn)) for k in range(n + 1)]
    high = math.sqrt(15 ** 2 - 3.5 ** 2)
    strip = [7 * k for k in range(n // 2 + 1)] + [complex(3.5 + 7 * k, high) for k in range(n // 2, -1, -1)]
    round_ = lambda p: sum(abs(p[i] - p[i - 1]) for i in range(len(p)))
    shapes = [round_(fan), round_(strip)]
    if n == 6:
        shapes.append(6 * 37 - 2 * (4 * 15 + 2 * 7))      # four base angles and two tips fill one point
    return round(min(shapes))

