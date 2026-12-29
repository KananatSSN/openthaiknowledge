"""ข้อ 33 — f′ = 12x²(x − 2) changes from − to + at 2.

``check`` compares values near the point."""
PARAMS = {'x': 2}
ANSWER = '4'
VARIANTS = [{'x': 3}, {'x': 1}]


def solve(x=2):
    d = 12 * x * x * (x - 2)
    return '2' if d > 0 else '1' if d < 0 else '4' if x else '5'


def check(x=2):
    def f(t):
        return 3 * t ** 4 - 8 * t ** 3 + 1
    a, b, c = f(x - 0.01), f(x), f(x + 0.01)
    return '4' if a > b < c else '3' if a < b > c else '2' if a < b < c else '1' if a > b > c else '5'
