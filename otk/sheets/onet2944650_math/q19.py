"""ข้อ 19 — f(x) = |x − 3| − 3 equals 2 at x = −2 and x = 8.

``check`` reads f from its two straight pieces."""
PARAMS = {'g': -2}
ANSWER = 1
VARIANTS = [{'g': 0}]                           # {0, 6}
OPTIONS = ((-2, 8), (-2, 2), (0, 6), (2, 4), (2, 8))


def solve(g=-2):
    d = abs(g) + 3
    return OPTIONS.index((3 - d, 3 + d)) + 1


def check(g=-2):
    points = []
    for (x1, y1), (x2, y2) in (((0, 0), (3, -3)), ((3, -3), (6, 0))):
        slope = (y2 - y1) / (x2 - x1)
        x = x1 + (abs(g) - y1) / slope
        if (slope < 0 and x <= 3) or (slope > 0 and x >= 3):
            points.append(x)
    return OPTIONS.index(tuple(points)) + 1
