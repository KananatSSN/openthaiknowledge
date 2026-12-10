"""ข้อ 32 — f′(−2) = 12·4 − 20 = 28.

The answer is f′(at). ``check`` uses a central difference."""

PARAMS = {'a': 4, 'b': 5, 'at': -2}
ANSWER = 28
VARIANTS = [{'at': 1}, {'at': 3}, {'a': 1, 'b': -2, 'at': 2}]


def solve(a=4, b=5, at=-2):
    return 3 * a * at * at + 2 * b * at


def check(a=4, b=5, at=-2):
    f = lambda x: a * x ** 3 + b * x * x
    return round((f(at + 1e-5) - f(at - 1e-5)) / 2e-5)
