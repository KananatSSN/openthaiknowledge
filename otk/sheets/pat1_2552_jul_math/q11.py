"""ข้อ 11 — sin(30° − 10°)/(sin 10° cos 10°) = 2.

The angles are ``n``·``deg`` and ``deg`` (3·10° and 10°). ``check`` evaluates the printed expression."""
import math

PARAMS = {'n': 3, 'deg': 10}
ANSWER = 2
VARIANTS = [{'n': 5}, {'n': 1}, {'n': 4, 'deg': 20}]


def solve(n, deg):
    t = math.radians(deg)
    return 2 * math.sin((n - 1) * t) / math.sin(2 * t)


def check(n, deg):
    t = math.radians(deg)
    return math.sin(n * t) / math.sin(t) - math.cos(n * t) / math.cos(t)
