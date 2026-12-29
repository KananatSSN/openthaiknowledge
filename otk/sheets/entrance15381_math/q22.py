"""ข้อ 22 — x²/10 + y²/16 = 1 has its vertices at (0, ±4), so r² = 20: x² + y² − 4x − 16 = 0.

``check`` finds the vertices as the farthest points of the curve."""
PARAMS = {'a': 16, 'b': 10}                     # ax² + by² = ab
ANSWER = '-4, 0, -16'
VARIANTS = [{'a': 25}, {'a': 36, 'b': 9}]


def solve(a=16, b=10):
    return f'-4, 0, {-a}'                       # the square of the long half-axis is a, on the Y axis


def check(a=16, b=10):
    far = max((x2 + (a * b - a * x2) / b, x2) for x2 in (k * b / 1000 for k in range(1001)))
    y2 = round(far[0] - far[1], 9)              # x = 0 there
    assert far[1] == 0
    r2 = 4 + y2
    return f'-4, 0, {4 - r2:g}'
