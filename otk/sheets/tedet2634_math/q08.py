"""ข้อ 8 — Four sides.

``check`` walks around the figure; p lists its corners."""
PARAMS = {'p': ((0, 6), (8, 6), (8, 0), (0, 2))}
ANSWER = 4
VARIANTS = [{'p': ((0, 6), (4, 8), (8, 6), (8, 0), (0, 2))}]


def solve(p=((0, 6), (8, 6), (8, 0), (0, 2))):
    return len(p)


def check(p=((0, 6), (8, 6), (8, 0), (0, 2))):
    sides, at = 0, 0
    while True:
        sides += 1
        at = (at + 1) % len(p)
        if p[at] == p[0]:
            return sides

