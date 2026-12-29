"""ข้อ 32 — the area is a triangle: ½ · 4 · 6.

``check`` adds strips, exact for a line."""
PARAMS = {'x': 4, 'y': 6}
ANSWER = 12
VARIANTS = [{'y': 5}, {'x': 3}]


def solve(x=4, y=6):
    return x * y / 2


def check(x=4, y=6):
    return round(sum(y / x * (i + 0.5) * x / 100 * x / 100 for i in range(100)), 9)
