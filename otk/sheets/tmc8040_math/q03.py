"""ข้อ 3 — x²(x − y) − y²(x − y) = (x − y)²(x + y) = 4 · 20000 = 80000.

``check`` computes the powers; y is the 9999."""
PARAMS = {'y': 9999}
ANSWER = 80000
VARIANTS = [{'y': 9998}]


def solve(y=9999):
    return (10001 - y) ** 2 * (10001 + y)


def check(y=9999):
    x = 10001
    return x ** 3 - x * x * y - x * y * y + y ** 3
