"""ข้อ 127 — D = (5, −1), the focus is (5, 4) and a² = 13, b² = 12: 12(y + 1)² − 13(x − 5)² = 156, so η = −469.

``check`` takes two points from the focal definition and solves for the coefficients; cx is the first coordinate of C."""
from math import dist

PARAMS = {'cx': 9}
ANSWER = -469
VARIANTS = [{'cx': 8}]
TOL = 1e-6


def solve(cx=9):
    d1, d2 = 2 + cx - 6, 1 + 3 - 5
    c = d1 - 1 - d2                    # the focus above D on y = x − 1
    a2 = (cx - 6) ** 2 + 4
    k = -12 / d2
    return k * (d2 * d2 - a2 * d1 * d1 / (c * c - a2) - a2)


def check(cx=9):
    B, C = (6, 5), (cx, 3)
    D = (2 + C[0] - B[0], 1 + C[1] - B[1])
    F = (D[0], D[0] - 1)
    assert 2 <= F[0] <= 6
    G = (D[0], 2 * D[1] - F[1])
    axis = 2 * dist(B, C)

    def height(x):
        lo, hi = float(D[1]), 1e4
        for _ in range(200):
            y = (lo + hi) / 2
            lo, hi = (y, hi) if dist((x, y), G) - dist((x, y), F) < axis else (lo, y)
        return lo
    beta = -12 / D[1]
    # beta·y² + 24y + alpha(x² − 2·D₁·x) + eta = 0 at two points
    (u1, w1), (u2, w2) = ((x * x - 2 * D[0] * x, -(beta * y * y + 24 * y)) for x in (D[0] + 1, D[0] + 3) for y in [height(x)])
    alpha = (w1 - w2) / (u1 - u2)
    return w1 - alpha * u1
