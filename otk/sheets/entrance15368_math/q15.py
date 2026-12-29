"""ข้อ 15 — the corners (150, 0), (0, 150) and (120, 60) give 7,500, 4,500 and 7,800.

``check`` goes through all whole points."""
PARAMS = {'p': (50, 30)}
ANSWER = 7800
VARIANTS = [{'p': (50, 20)}, {'p': (30, 50)}]


def solve(p=(50, 30)):
    return max(p[0] * x + p[1] * y for x, y in ((0, 0), (150, 0), (0, 150), (120, 60)))


def check(p=(50, 30)):
    return max(p[0] * x + p[1] * y for x in range(151) for y in range(151) if 6 * x + 3 * y <= 900 and 3 * x + 4 * y <= 600)
