"""ข้อ 24 — (x − 1)(x² − 4)/(4 − x²) = 1 − x, so a = −1 and b = 3.

``check`` evaluates close to 2 and −2."""
PARAMS = {'c': 1}                               # (x − c)(x² − 4) above
ANSWER = '-1, 3'
VARIANTS = [{'c': 3}, {'c': -1}]


def solve(c=1):
    return f'{c - 2}, {c + 2}'


def check(c=1):
    def f(x):
        return (x ** 3 - c * x * x - 4 * x + 4 * c) / (4 - x * x)
    a, b = (round((f(p + 1e-5) + f(p - 1e-5)) / 2, 3) + 0 for p in (2, -2))
    return f'{a:g}, {b:g}'
