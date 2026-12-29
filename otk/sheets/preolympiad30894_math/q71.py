"""ข้อ 71 — Each angle is 30°: AE = 2/√3, AB = 2√3, EB = 4/√3 and the area is ½·EB·AD = 4/√3.

AD = h. ``check`` uses ½·DE·DB·sin 30°."""
import math

PARAMS = {'h': 2}
ANSWER = 4 / math.sqrt(3)
VARIANTS = [{'h': 3}, {'h': 5}, {'h': 1}]


def solve(h=2):
    return h * h * (math.tan(math.radians(60)) - math.tan(math.radians(30))) / 2


def check(h=2):
    de, db = h / math.cos(math.radians(30)), h / math.cos(math.radians(60))
    return de * db * math.sin(math.radians(30)) / 2
