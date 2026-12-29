"""ข้อ 21 — Multiplying by the inverse gives a = 7, b = 2, c = −9, d = −1, so 2a + b + c + d = 6.

``check`` searches whole numbers column by column."""

PARAMS = {'right': ((-2, 1), (3, 4))}
ANSWER = 6
VARIANTS = [{'right': ((1, 0), (2, 5))}, {'right': ((4, -1), (7, 2))}, {'right': ((0, 3), (-2, 6))}]


def solve(right=((-2, 1), (3, 4))):
    (p, q), (r, s) = right
    a, b, c, d = r - 2 * p, s - 2 * q, 3 * p - r, 3 * q - s
    return 2 * a + b + c + d


def check(right=((-2, 1), (3, 4))):
    def column(u, v):
        return next((x, y) for x in range(-40, 41) for y in range(-40, 41) if x + y == u and 3 * x + 2 * y == v)
    (a, c), (b, d) = (column(right[0][j], right[1][j]) for j in (0, 1))
    return 2 * a + b + c + d
