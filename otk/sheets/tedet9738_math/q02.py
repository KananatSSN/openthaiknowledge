"""ข้อ 2 — 4 + 3 + 2.5. The answer is the option number.

``check`` walks around the figure; o is in millimetres."""
PARAMS = {'o': [55, 95, 10, 135, 150]}
ANSWER = 2
VARIANTS = [{'o': [95, 10, 135, 150, 55]}]


def solve(o=[55, 95, 10, 135, 150]):
    return o.index(40 + 30 + 25) + 1


def check(o=[55, 95, 10, 135, 150]):
    height = 0
    for dx, dy in ((0, 40), (-50, 0), (0, 30), (24, 0), (0, 25), (-70, 0)):
        height += dy
    return next(k for k, x in enumerate(o, 1) if x == height)

