"""ข้อ 24 — In each quadrant it is a piece of a line that joins two of the points (±a, 0), (0, ±a): a square.

``check`` compares the five pictures on a grid, with a = 4."""
PARAMS = {'inner': False}                       # |x| + |y|, or |x + y|
ANSWER = '1'
VARIANTS = [{'inner': True}]


def solve(inner=False):
    return '3' if inner else '1'


def check(inner=False):
    G = [(x / 2, y / 2) for x in range(-16, 17) for y in range(-16, 17)]
    S = {(x, y) for x, y in G if (abs(x + y) if inner else abs(x) + abs(y)) == 4}
    corners = ((4, 0), (0, 4), (-4, 0), (0, -4))
    square = {(p[0] + (q[0] - p[0]) * k / 8, p[1] + (q[1] - p[1]) * k / 8) for p, q in zip(corners, corners[1:] + corners[:1]) for k in range(9)}
    opts = (square, {p for p in G if p[0] == p[1]}, {p for p in G if p[1] in (4 - p[0], -4 - p[0])}, set(corners), {p for p in G if p[0] ** 2 + p[1] ** 2 == 16})
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == S)
