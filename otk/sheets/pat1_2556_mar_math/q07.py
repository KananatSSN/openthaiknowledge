"""ข้อ 7 — ก: xy > 0 leaves one y for each x on the circle. ข: f⁻¹(25) = 5 and 3x − 1 = 5 at x = 2: g(5) = 8 + 6 = 14. Both are right.

``sign`` is the condition of ก ('xy>0', 'y>0' or 'x>0'), ``at`` the 25 and ``claim`` the 14. ``check`` works from a table of
points."""
import math
from fractions import Fraction

PARAMS = {'sign': 'xy>0', 'at': 25, 'claim': 14}
ANSWER = 'กข'
VARIANTS = [{'sign': 'x>0'}, {'sign': 'y>0', 'claim': 20}, {'at': -3, 'claim': 0}]


def solve(sign, at, claim):
    t = Fraction(math.isqrt(at)) if at > 0 else Fraction(at + 2)
    x = (t + 1) / 3
    return ('ก' if sign != 'x>0' else '') + ('ข' if 2 * x * x + 3 * x == claim else '') or 'ไม่มี'


def check(sign, at, claim):
    ok = {'xy>0': lambda x, y: x * y > 0, 'y>0': lambda x, y: y > 0, 'x>0': lambda x, y: x > 0}[sign]
    seen, first = {}, True
    for k in range(1, 720, 2):                           # points at half degrees, never on an axis
        x, y = 2 * math.cos(math.radians(k / 2)), 2 * math.sin(math.radians(k / 2))
        if ok(x, y):
            key = round(x, 9)
            first &= seen.setdefault(key, round(y, 9)) == round(y, 9)
    f = lambda x: x - 2 if x <= 0 else x * x
    t = next(Fraction(k, 6) for k in range(-120, 121) if f(Fraction(k, 6)) == at)
    x = next(Fraction(k, 18) for k in range(-200, 201) if 3 * Fraction(k, 18) - 1 == t)
    return ('ก' if first else '') + ('ข' if 2 * x * x + 3 * x == claim else '') or 'ไม่มี'
