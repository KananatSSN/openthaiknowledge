"""ข้อ 6 — x = 13 or 1: the equation has exactly two solutions, so option 3 is the false one.

The answer lists the false options by number. ``check`` finds the solutions by trying whole numbers."""
PARAMS = {'centre': 7, 'distance': 6}
ANSWER = '3'
VARIANTS = [{'distance': 2}, {'centre': 8, 'distance': 1}]


def listed(roots):
    options = (any(10 < r < 15 for r in roots), sum(roots) == 14, len(roots) > 2, min(roots) < 3)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t)


def solve(centre=7, distance=6):
    return listed(sorted({centre - distance, centre + distance}))


def check(centre=7, distance=6):
    return listed([x for x in range(-100, 101) if abs(x - centre) == distance])
