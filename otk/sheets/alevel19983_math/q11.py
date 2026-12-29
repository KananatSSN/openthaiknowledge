"""ข้อ 11 — f(1) = −16 and f′(1) = −4 with least value −18 give f(x) = 2(x − 2)² − 18; the area over [0, 3] is 48.

``check`` writes f as Ax² + Bx + C and adds thin strips by Simpson's rule."""

PARAMS = {'least': -18, 'end': 3}
ANSWER = 48
VARIANTS = [{'end': 2}, {'end': 4}, {'least': -17}]


def solve(least=-18, end=3):
    rise = -16 - least                           # a(1 − h)² = rise and 2a(1 − h) = −4
    h = 1 + rise / 2
    a = rise / (1 - h) ** 2
    assert a * h * h + least <= 0 and a * (end - h) ** 2 + least <= 0
    return -(a * ((end - h) ** 3 + h ** 3) / 3 + least * end)


def check(least=-18, end=3):
    A = -4 / (least + 16)
    B, C = -4 - 2 * A, A - 12
    n, w = 200, end / 200
    y = [abs(A * (i * w) ** 2 + B * i * w + C) for i in range(n + 1)]
    return w / 3 * (y[0] + y[-1] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]))
