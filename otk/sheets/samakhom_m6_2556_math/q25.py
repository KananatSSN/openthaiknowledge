"""ข้อ 25 — (2 sin 40° + sin 20°)/cos 20° with 2 sin 40° = 2 sin(60° − 20°) = √3 cos 20° − sin 20°: √3.

``deg`` is the 20. ``solve`` writes t as 60° − (60° − t); ``check`` adds the two terms."""
import math

PARAMS = {'deg': 20}
ANSWER = math.sqrt(3)
VARIANTS = [{'deg': 40}, {'deg': 10}, {'deg': 50}]


def solve(deg):
    r = math.radians
    extra = 2 * math.sin(r(2 * deg)) - 2 * math.sin(r(60 - deg))    # 0 for 20°
    return math.sqrt(3) + extra / math.cos(r(deg))


def check(deg):
    t = math.radians(deg)
    return 4 * math.sin(t) + math.tan(t)
