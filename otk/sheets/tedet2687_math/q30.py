"""ข้อ 30 — 5 + 72 + 10.

``check`` walks with every angle until the figure closes; n is the number of sides."""
import math

PARAMS = {'n': 5}
ANSWER = 87
VARIANTS = [{'n': 6}]


def solve(n=5):
    return n + 360 // n + 10


def check(n=5):
    for turn in range(1, 360):
        x = y = way = 0
        for k in range(1, 400):
            way += turn
            x += 10 * math.cos(math.radians(way))
            y += 10 * math.sin(math.radians(way))
            if abs(x) + abs(y) < 1e-6:
                break
        if k == n:
            return k + turn + 10
    return None
