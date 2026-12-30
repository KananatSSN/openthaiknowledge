"""ข้อ 24 — 150° at 17:00 and 10° at 16:20.

``check`` turns both hands minute by minute; t lists the times."""
from fractions import Fraction

PARAMS = {'t': (1500, 1620, 1700, 1830, 2130)}
ANSWER = 40
VARIANTS = [{'t': (1500, 1620, 1650, 1830, 2130)}]


def solve(t=(1500, 1620, 1700, 1830, 2130)):
    def angle(x):
        a = abs(30 * (x // 100 % 12) + Fraction(x % 100, 2) - 6 * (x % 100))
        return min(a, 360 - a)
    minutes = lambda x: x // 100 * 60 + x % 100
    return abs(minutes(max(t, key=angle)) - minutes(min(t, key=angle)))


def check(t=(1500, 1620, 1700, 1830, 2130)):
    seen = []
    for minute in range(24 * 60):            # half degrees since midnight
        if minute // 60 * 100 + minute % 60 in t:
            a = (12 * minute - minute) % 720
            seen.append((min(a, 720 - a), minute))
    return abs(max(seen)[1] - min(seen)[1])

