"""ข้อ 7 — cot 10° = (1 + cos 20°)/sin 20°; the product comes to 4.

``deg`` is the 10. ``solve`` uses only sin and cos of the double angle; ``check`` works the printed form out."""
import math

PARAMS = {'deg': 10}
ANSWER = 4
VARIANTS = [{'deg': 15}, {'deg': 30}, {'deg': 40}]


def solve(deg):
    s, c = math.sin(math.radians(2 * deg)), math.cos(math.radians(2 * deg))
    return (1 + c - 3 * math.sqrt(3) * s) * (1 + 2 * c) / (s * s)


def check(deg):
    t = math.radians(deg)
    return (1 / math.tan(t) - 3 * math.sqrt(3)) * (1 / math.sin(2 * t) + 2 / math.tan(2 * t))
