"""ข้อ 16 — a: f(−2) = −3, g(−3) = 10, and x³ + 2 = 10 gives 2; b: f⁻¹ undoes f, leaving g(−2) = 4.

``check`` searches for the numbers f sends to the values."""
PARAMS = {'x': -2}
ANSWER = '2, 4'
VARIANTS = [{'x': 0}, {'x': -1}]


def _f(x):
    return 2 * x + 1 if x < 1 else x ** 3 + 2


def _g(x):
    return x * x - x - 2


def solve(x=-2):
    y = _g(_f(x))
    a = (y - 1) / 2 if y < 3 else round((y - 2) ** (1 / 3), 9)
    return f'{a:g}, {_g(x):g}'


def check(x=-2):
    def undo(y):
        return next(i / 2 for i in range(-200, 201) if _f(i / 2) == y)
    return f'{undo(_g(_f(x))):g}, {undo(_f(_g(x))):g}'
