"""ข้อ 11 — The diagonals of figure 1 have the slopes 1 and −1. The answer is the option number.

``check`` compares the squares over the sides; y is the height of the upper right corner of figure 1."""
PARAMS = {'y': 1}
ANSWER = 1
VARIANTS = [{'y': 2}]


def solve(y=1):
    return 1 if (4 - y) * 2 == 3 * 2 else None


def check(y=1):
    # the diagonals are perpendicular when AB² + CD² = BC² + DA²
    fig = (((1, 2), (4, y), (3, 4), (1, 4)), ((1, 4), (3, 2), (5, 2), (5, 4)), ((1, 1), (5, 1), (5, 3), (1, 3)), ((1, 2), (4, 1), (6, 2), (3, 3)))

    def sq(p, r):
        return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2
    return next((k for k, (a, b, c, d) in enumerate(fig, 1) if sq(a, b) + sq(c, d) == sq(b, c) + sq(d, a)), None)

