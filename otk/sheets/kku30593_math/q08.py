"""ข้อ 8 — y = x² − 4x + 7 = (x − 2)² + 3: the lowest point is (2, 3).

The answer is the vertex. ``check`` scans for the smallest value."""

PARAMS = {'b': -4, 'c': 7}
ANSWER = (2, 3)
VARIANTS = [{'b': 6}, {'c': -1}, {'b': -10, 'c': 30}]


def solve(b=-4, c=7):
    h = -b // 2 if b % 2 == 0 else -b / 2
    return (h, h * h + b * h + c)


def check(b=-4, c=7):
    xs = [k / 2 for k in range(-200, 201)]
    x = min(xs, key=lambda t: t * t + b * t + c)
    x = int(x) if x == int(x) else x
    return (x, x * x + b * x + c)
