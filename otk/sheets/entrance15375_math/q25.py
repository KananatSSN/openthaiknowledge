"""ข้อ 25 — the point is (−1, 4) with slope 6 − 2 = 4: y = 4x + 8 meets the axes at (−2, 0) and (0, 8), area 8.

``check`` finds the slope m for which the cubic minus the line has a double root."""
PARAMS = {'c': 5, 'x0': -1}
ANSWER = 8
VARIANTS = [{'c': 1}, {'x0': 1}]


def solve(c=5, x0=-1):
    y = 2 * x0 ** 3 + x0 * x0 + c
    m = 6 * x0 * x0 + 2 * x0
    k = y - m * x0
    return abs(k * k / m) / 2


def check(c=5, x0=-1):
    y = 2 * x0 ** 3 + x0 * x0 + c
    # 2x³ + x² + c − y = (x − x0)(2x² + px + q), and the line's slope is the second factor at x0
    p = 1 + 2 * x0
    q = p * x0
    assert -q * x0 == c - y
    m = 2 * x0 * x0 + p * x0 + q
    A, B = (x0 - y / m, 0), (0, y - m * x0)
    return abs(A[0] * B[1] - A[1] * B[0]) / 2
