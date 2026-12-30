"""ข้อ 18 — DEG and FCG lie on DC with the same height, so together they are half of the rectangle: 1012.5 − 579 = 433.5.

``check`` uses coordinates; deg is the 579."""
PARAMS = {'deg': 579}
ANSWER = 433.5
TOL = 1e-6
VARIANTS = [{'deg': 500}]


def solve(deg=579):
    return 2025 / 2 - deg


def check(deg=579):
    w, h = 81.0, 25.0
    e = 2 * 345 / h
    f, g = e + 2 * 234 / h, 2 * deg / h
    assert e < f <= w and g <= w

    def area(a, b, c):
        return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    assert abs(area((0, h), (e, 0), (g, h)) - deg) < 1e-9
    return area((f, 0), (w, h), (g, h))

