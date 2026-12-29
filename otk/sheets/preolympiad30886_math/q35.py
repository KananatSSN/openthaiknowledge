"""ข้อ 35 — y = 12 − (x + 3)², so the greatest value is 12, not −24; the other three facts hold.

y = c − 6x − x²; the options keep their printed numbers. ``check`` scans the curve."""

PARAMS = {'c': 3}
ANSWER = 'ข'
VARIANTS = [{'c': 5}, {'c': 0}, {'c': -33}]


def solve(c=3):
    top = c + 9
    truth = {'ก': True, 'ข': top == -24, 'ค': top == 12, 'ง': c == 3}
    return ', '.join(k for k, t in truth.items() if not t)


def check(c=3):
    points = [(x, c - 6 * x - x * x) for x in range(-30, 31)]
    y, x = max((y, x) for x, y in points)
    truth = {'ก': points[0][1] < y > points[-1][1], 'ข': y == -24, 'ค': (x, y) == (-3, 12), 'ง': (0, 3) in points}
    return ', '.join(k for k, t in truth.items() if not t)
