"""ข้อ 4 — The rectangle, the square and the slanted one.

``check`` strikes out the figures with curves or three corners; f lists the corners, 0 for a curved figure."""
PARAMS = {'f': (0, 4, 3, 0, 0, 4, 3, 4, 0, 0)}
ANSWER = 3
VARIANTS = [{'f': (0, 4, 3, 4, 0, 4, 3, 4, 0, 0)}]


def solve(f=(0, 4, 3, 0, 0, 4, 3, 4, 0, 0)):
    return f.count(4)


def check(f=(0, 4, 3, 0, 0, 4, 3, 4, 0, 0)):
    return len(f) - sum(v < 4 or v > 4 for v in f)

