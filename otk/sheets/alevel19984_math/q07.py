"""ข้อ 7 — cot x − tan x = 2 cot 2x, and 2 cot 30° = 2√3.

``check`` evaluates both parts."""
import math

PARAMS = {'deg': 15}
ANSWER = 2 * math.sqrt(3)
VARIANTS = [{'deg': 22.5}, {'deg': 30}, {'deg': 75}]


def solve(deg=15):
    return 2 / math.tan(math.radians(2 * deg))


def check(deg=15):
    t = math.radians(deg)
    return math.cos(t) / math.sin(t) - math.sin(t) / math.cos(t)
