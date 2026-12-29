"""ข้อ 12 — The path covers (5 + 2x)(8 + 2x) − 40 = 4x² + 26x for x > 0: part of an upward parabola from (0, 0).

The options are printed in words. The answer is (coefficient of x², of x, value next to 0).
``check`` measures the four strips and corners."""

PARAMS = {'width': 5, 'length': 8}
ANSWER = (4, 26, 0)
VARIANTS = [{'width': 6}, {'length': 12}, {'width': 3, 'length': 4}]


def solve(width=5, length=8):
    return (4, 2 * (width + length), 0)


def check(width=5, length=8):
    def path(x):
        return 2 * x * length + 2 * x * width + 4 * x * x
    a = (path(3) - 2 * path(2) + path(1)) / 2
    b = path(2) - path(1) - 3 * a
    return (a, b, path(1) - a - b)
