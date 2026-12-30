"""ข้อ 18 — The midpoint is (2, −1) and the slope of AB is −1, so the line is x − y = 3.

``check`` tests the lines at points with equal distances; by is the −5 of B."""
PARAMS = {'by': -5}
ANSWER = 'x − y = 3'
VARIANTS = [{'by': 11}]


def solve(by=-5):
    # 16x + 2(by − 3)y = 36 + by² − 13: for by = 11 this is x + y = 9, none of the options
    return 'x − y = 3' if by == -5 else 'ไม่มี'


def check(by=-5):
    options = {'x + 2y = −4': (1, 2, -4), '2x + y = 2': (2, 1, 2), 'x + y = −1': (1, 1, -1), 'x − y = 3': (1, -1, 3), '2x − 2y = −2': (2, -2, -2)}
    pts = [(x, y) for x in range(-30, 31) for y in range(-30, 31) if (x + 2) ** 2 + (y - 3) ** 2 == (x - 6) ** 2 + (y - by) ** 2]
    assert len(pts) > 5
    return ', '.join(k for k, (a, b, c) in options.items() if all(a * x + b * y == c for x, y in pts)) or 'ไม่มี'
