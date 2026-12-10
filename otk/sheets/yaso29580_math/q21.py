"""ข้อ 1.21 — the vertex at x = 2 gives a = 4, and −4 + 8 + b = 16 gives b = 12: the distance is √160 = 4√10.

The answer is |(a, b)| for vertex (h, k). ``check`` scans a and b."""

PARAMS = {'h': 2, 'k': 16}
ANSWER = 12.649110640673518
VARIANTS = [{'h': 3}, {'k': 10}, {'h': -1, 'k': 5}]
TOL = 1e-9


def solve(h=2, k=16):
    import math
    a = 2 * h
    b = k - (-h * h + a * h)
    return math.hypot(a, b)


def check(h=2, k=16):
    import math
    for a in range(-100, 101):
        xs = [h + i / 10 for i in range(-50, 51)]
        b = k + h * h - a * h
        ys = [-x * x + a * x + b for x in xs]
        if abs(max(ys) - k) < 1e-9 and abs(xs[ys.index(max(ys))] - h) < 1e-9:
            return math.hypot(a, b)
    return None
