"""ข้อ 25 — The vertices are (1, 7), (4, 7), (1, −2), (−2, −2): a parallelogram of area 3 · 9 = 27.

``solve`` uses the shoelace rule; ``check`` splits it along x = 1."""
PARAMS = {'c': 8}
ANSWER = 27
VARIANTS = [{'c': 9}]


def solve(c=8):
    points = []
    for a, b, k in ((1, -2, c), (-1, 8, -9), (1, -2, -1), (-1, -4, -6)):
        x = -b / (2 * a)
        points.append((x, a * x * x + b * x + k))
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(points, points[1:] + points[:1]))) / 2


def check(c=8):
    diagonal = (c - 1) - (-1 - 1)
    return diagonal * (4 - 1) / 2 + diagonal * (1 - -2) / 2
