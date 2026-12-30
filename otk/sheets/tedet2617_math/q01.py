"""ข้อ 1 — 6 quadrilaterals, 3 circles.

``check`` takes away one of each shape as long as possible; n lists circles, triangles and quadrilaterals."""
PARAMS = {'n': (3, 4, 6)}
ANSWER = 3
VARIANTS = [{'n': (3, 4, 5)}]


def solve(n=(3, 4, 6)):
    return max(n) - min(n)


def check(n=(3, 4, 6)):
    left = list(n)
    while min(left):
        left = [v - 1 for v in left]
    return sorted(left)[-1]

