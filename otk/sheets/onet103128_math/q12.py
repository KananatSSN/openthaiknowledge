"""ข้อ 12 — The axis is x = 1 and the vertex (1, −8) is in quadrant 4, so only (ข) is right.

The answer lists the right statements. ``check`` finds the lowest whole-number point."""
PARAMS = {'a': 2, 'b': -4, 'c': -6}
ANSWER = 'ข'
VARIANTS = [{'b': 4}, {'c': 6}]


def solve(a=2, b=-4, c=-6):
    h = -b / (2 * a)
    k = c - b * b / (4 * a)
    return ', '.join(n for n, t in (('ก', h == -1), ('ข', h > 0 > k)) if t) or 'ไม่มี'


def check(a=2, b=-4, c=-6):
    k, h = min((a * x * x + b * x + c, x) for x in range(-50, 51))
    symmetric = all(a * (-1 + t) ** 2 + b * (-1 + t) == a * (-1 - t) ** 2 + b * (-1 - t) for t in range(1, 5))
    return ', '.join(n for n, t in (('ก', symmetric), ('ข', h > 0 and k < 0)) if t) or 'ไม่มี'
