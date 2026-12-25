"""ข้อ 15 — |u⃗ + v⃗|² = 1 + 9 + 3 = 13 and |2u⃗ − v⃗|² = 4 + 9 − 6 = 7: √(13/7).

``v`` and ``deg`` are the 3 and 60°. ``check`` uses coordinates."""
import math

PARAMS = {'v': 3, 'deg': 60}
ANSWER = math.sqrt(13 / 7)
VARIANTS = [{'deg': 90}, {'deg': 120}, {'v': 5}]


def solve(v, deg):
    dot = v * math.cos(math.radians(deg))
    return math.sqrt((1 + v * v + 2 * dot) / (4 + v * v - 4 * dot))


def check(v, deg):
    x, y = v * math.cos(math.radians(deg)), v * math.sin(math.radians(deg))
    return math.hypot(1 + x, y) / math.hypot(2 - x, y)
