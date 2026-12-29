"""ข้อ 27 — f(1) = 6, f(6) = 31 and f(31) = 156.

``check`` uses the formula for f three times: 125x + 31."""

PARAMS = {'a': 5, 'b': 1, 'x': 1}
ANSWER = 156
VARIANTS = [{'x': 2}, {'a': 3, 'b': 2}, {'b': -4, 'x': 3}]


def solve(a=5, b=1, x=1):
    for _ in range(3):
        x = a * x + b
    return x


def check(a=5, b=1, x=1):
    return a ** 3 * x + b * (a * a + a + 1)
