"""ข้อ 13 — Focus (2, 1), midpoint (−1, 2), r² = 10: the constant is 4 + 1 − 10.

``check`` puts the midpoint in the equation."""
PARAMS = {'px': -4}
ANSWER = -5
VARIANTS = [{'px': 0}]


def solve(px=-4):
    return 5 - (((px - 2) / 2) ** 2 + 1)


def check(px=-4):
    # the focus: the point (2, f) as far from (6, 1) of the curve as the line y = −2 − f is
    f = next(j / 10 for j in range(-9, 100) if abs((4 ** 2 + (1 - j / 10) ** 2) - (1 + 2 + j / 10) ** 2) < 1e-9)
    x, y = (px + 2) / 2, (3 + f) / 2
    return -(x * x + y * y - 4 * x - 2 * f * y)
