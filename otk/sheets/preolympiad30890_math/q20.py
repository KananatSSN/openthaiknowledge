"""ข้อ 20 — √((16 − a)a) = 8 gives a = 8, so the legs are √8 and 2√8 and the hypotenuse is √40 = 2√10.

Legs √(m − a) and 2√a with area m/2, which forces a = m/2. ``check`` scans a for that area."""
import math

PARAMS = {'m': 16}
ANSWER = 2 * math.sqrt(10)
VARIANTS = [{'m': 10}, {'m': 20}, {'m': 6}]


def solve(m=16):
    return math.sqrt(m + 3 * m / 2)              # (m − a) + 4a


def check(m=16):
    a = min((i / 100 for i in range(1, 100 * m)), key=lambda a: abs(math.sqrt(m - a) * 2 * math.sqrt(a) / 2 - m / 2))
    return math.hypot(math.sqrt(m - a), 2 * math.sqrt(a))
