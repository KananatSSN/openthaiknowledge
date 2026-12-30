"""ข้อ 23 — Every new square cuts off four triangles.

``check`` counts them from the corners of nested squares; n is the 50."""
PARAMS = {'n': 50}
ANSWER = 200
VARIANTS = [{'n': 30}]


def solve(n=50):
    return 4 * n


def check(n=50):
    count = 0
    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for _ in range(n):
        inner = [(a[0] + b[0], a[1] + b[1]) for a, b in zip(square, square[1:] + square[:1])]      # twice the size
        outer = [(2 * x, 2 * y) for x, y in square]
        for k in range(4):
            p, r, s = inner[k - 1], outer[k], inner[k]
            count += (r[0] - p[0]) * (s[1] - p[1]) != (r[1] - p[1]) * (s[0] - p[0])
        square = inner
    return count

