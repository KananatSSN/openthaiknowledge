"""ข้อ 9 — ก: multiply by cos 10° − sin 10°: (1 − sin 20°)/cos 20°. ข: √3 cos 20° − sin 20° = 2 sin 40° = 4 sin 20° cos 20°. Both are
right.

``deg`` is the 10° of ก (the right side keeps 20°) and ``k`` the 4 of ข. ``check`` evaluates both sides."""
import math

PARAMS = {'deg': 10, 'k': 4}
ANSWER = 'กข'
VARIANTS = [{'deg': 20}, {'k': 2}, {'deg': 5, 'k': 3}]


def solve(deg, k):
    return ('ก' if 2 * deg == 20 else '') + ('ข' if k == 4 else '') or 'ไม่มี'


def check(deg, k):
    r = math.radians
    s, c, a = math.sin(r(deg)), math.cos(r(deg)), r(20)
    first = abs((c - s) / (c + s) - (1 / math.cos(a) - math.tan(a))) < 1e-9
    second = abs(math.sqrt(3) / math.tan(a) - 1 - k * math.cos(a)) < 1e-9
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
