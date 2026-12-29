"""ข้อ 44 — 8x + 10y is least, 320, at (40, 0).

``check`` tries all whole numbers."""
PARAMS = {'p': (8, 10)}
ANSWER = 1180
VARIANTS = [{'p': (10, 8)}, {'p': (12, 12)}]


def solve(p=(8, 10)):
    return max(1500 - p[0] * x - p[1] * y for x, y in ((40, 0), (80, 0), (80, 20), (30, 70), (0, 70), (0, 40)))


def check(p=(8, 10)):
    return max(1500 - p[0] * x - p[1] * y for x in range(81) for y in range(71) if 40 <= x + y <= 100)
