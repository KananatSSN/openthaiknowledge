"""ข้อ 60 — Both equations are x + y = 5, one line drawn twice; it meets the axes at 5, not −5.

The second equation is 3(x + y) = c. ``check`` counts common points."""

PARAMS = {'c': 15}
ANSWER = 'ข'
VARIANTS = [{'c': 12}, {'c': 0}, {'c': -15}]


def solve(c=15):
    same = c == 15
    truth = {'ก': False, 'ข': same, 'ค': False, 'ง': False}      # equal slopes; (0, −5) is not on an X axis
    return ', '.join(k for k, t in truth.items() if t) or 'ไม่มี'


def check(c=15):
    first = {(x, 5 - x) for x in range(-20, 21)}
    second = {(x, y) for x in range(-20, 21) for y in range(-40, 41) if 3 * (x + y) == c}
    common = first & second
    truth = {'ก': len(common) == 1, 'ข': len(common) == 41, 'ค': (0, -5) in common, 'ง': (-5, 0) in common}
    return ', '.join(k for k, t in truth.items() if t) or 'ไม่มี'
